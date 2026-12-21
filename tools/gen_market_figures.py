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
import datetime as _dt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market_data as md  # noqa: E402
from svgkit import (  # noqa: E402
    ROOT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, BG0,
    FS_KICKER, FS_BODY, FS_SMALL, FS_MIN, Canvas, text, wrap as _wrap_base, fit, text_width, esc,
    BLOCKED, PLANNED, T1, T2, PANEL_HI,
)

W = 1200
OUT = "docs/assets/market"
RSVG = "/opt/homebrew/bin/rsvg-convert"
SPREAD_RULE = 2.0          # brief's rule of thumb: "a spread above about 2x means the definitions differ"
NB = " "
SEPM = "\x1f"          # marks a " \u00b7 " separator that may be dropped at a line break (a line never starts or ends with "\u00b7")
LANGS = ("en", "ru")


def sep_wrap(s, size, width, bold, base):
    """Wrap with `base`; a SEPM mark is a ' · ' between segments: kept inside a line, dropped when the line breaks there."""
    if SEPM not in s:
        return base(s, size, width, bold)
    segs = s.split(SEPM)
    lines = base(segs[0], size, width, bold)
    cur = lines.pop()
    for seg in segs[1:]:
        trial = cur + " \u00b7 " + seg
        if text_width(trial, size, bold) <= width:
            cur = trial
        else:
            lines.append(cur)
            w = base(seg, size, width, bold)
            lines += w[:-1]
            cur = w[-1]
    lines.append(cur)
    return lines


def wrap(s, size, width, bold=False):
    return sep_wrap(loc(s), size, width, bold, _wrap_base)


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
VLOG = {}
for _r in md.load("MARKET_VERIFICATION_LOG.csv"):
    VLOG.setdefault(_r["id"], []).append(_r)
TABLES = {"R": FIG, "D": DER, "S": DER, "C": CLM, "A": ASM}
FIG_ID = re.compile(r"R\d+-\d{3,4}$")
RID = r"R\d+-\d{3,4}"                      # a figure-row id inside a formula text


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


# Status, gap-result, verdict, check-result and outcome words in Russian figures (design decision 2026-12-21: the RU
# figures say them in Russian; row ids stay as they are). The registers and the RU pages keep the Latin codes; the
# code -> word table is here, and every RU literal passes through ru_terms() via tt().
RU_TERM = {
    "VERIFIED": "проверено", "NOT VERIFIED": "не проверено", "SECONDARY": "вторичный источник",
    "THIRD-PARTY ESTIMATE": "оценка третьей стороны", "REPOSITORY CLAIM": "заявление репозитория", "SCENARIO": "сценарий",
    "PUBLIC BUT OLD": "публично, но устарело", "NOT DISCLOSED": "не раскрыто", "UNKNOWN": "неизвестно",
    "CONTRADICTED": "опровергнуто", "UNCONFIRMED": "не подтверждено", "SECONDARY only": "только вторичный источник",
    "PARTLY CLOSED": "частично закрыто", "CLOSED": "закрыто",
    "CONFIRMED": "подтверждено", "CONFIRMED_WITH_CORRECTION": "подтверждено с поправкой", "NOT_PRIMARY": "не первоисточник",
    "SOURCE_UNREACHABLE": "источник недоступен", "SCOPE_MISMATCH": "другой охват", "VALUE_MISMATCH": "значение не совпало",
    "QUOTE_NOT_FOUND": "цитата не найдена",
    "contradicted": "опровергнуто", "unconfirmed": "не подтверждено", "consistent": "согласуется",
    "not_comparable": "несопоставимо", "not_checked": "не проверялось",
    "profitable": "прибыльна", "loss_making": "убыточна", "bankrupt_or_ch11": "банкротство / гл. 11", "wound_down": "свёрнута",
    "acquired": "поглощена", "acquisition_agreed": "поглощение согласовано", "restructuring": "реструктуризация",
    "write_down": "списание", "operating_no_accounts": "работает, без цифр", "unknown": "неизвестно",
}
_RU_TERM_RX = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in sorted(RU_TERM, key=len, reverse=True)) + r")(?![\w-])")
RU_GLUE = tuple(sorted({v for v in RU_TERM.values() if " " in v}, key=len, reverse=True))   # never broken by a wrap


def ru_terms(s):
    return _RU_TERM_RX.sub(lambda mo: RU_TERM[mo.group(1)], s)


def term(k, lang):
    """A register code (status, verdict, check result, outcome) as the figure language says it."""
    return k if lang == "en" else RU_TERM.get(k, k)


# Codes inserted into RU text from the registers (counts, lists, row statuses) are translated where the text is
# wrapped or put, so it is measured in Russian. Only codes that cannot be an English word in a quotation are
# translated there (capitals or an underscore); plain lower-case codes go through term() at their call site.
LANG_NOW = ["en"]
_RU_CODE_RX = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in sorted(RU_TERM, key=len, reverse=True)
                                                    if k.upper() == k or "_" in k or k == "SECONDARY only") + r")(?![\w-])")


def loc(s):
    return _RU_CODE_RX.sub(lambda mo: RU_TERM[mo.group(1)], s) if LANG_NOW[0] == "ru" and isinstance(s, str) else s


def tt(lang):
    LANG_NOW[0] = lang          # every figure function starts with T = tt(lang)
    return lambda en, ru: en if lang == "en" else ru_terms(ru)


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
    return term(status, lang)


MONTHS = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
          "ru": ["янв.", "фев.", "мар.", "апр.", "май", "июн.", "июл.", "авг.", "сен.", "окт.", "ноя.", "дек."]}


def mon(period, lang):
    y, m = period.split("-")
    return "%s %s" % (MONTHS[lang][int(m) - 1], y)


RU_MONTH_FULL = {"January": "январь", "February": "февраль", "March": "март", "April": "апрель", "May": "май",
                 "June": "июнь", "July": "июль", "August": "август", "September": "сентябрь",
                 "October": "октябрь", "November": "ноябрь", "December": "декабрь"}
ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV"}


PERIOD_EXTRA = ((r"^(\d{4}-\d{4}) competition$", r"конкурс \1"), (r"\b[Cc]losed\b", "закрыто"), (r"\bcompleted\b", "завершено"),
                (r"\bacquired\b", "приобретено"), (r"\bagreement\b", "соглашение"), (r"^(\d{4}-\d{4}) studies$", r"исследования \1"), (r"\bholiday sale prices read\b", "цены распродажи на"), (r"\(holiday sale\)", "(праздничная распродажа)"),
                (r"\(United States\)", "(США)"), (r"\(seller page\)", "(страница продавца)"),
                (r"\b(\d{3})0s\b", r"\g<1>0-е"),(r"\bprogramme end\b", "конец программы"), (r"\btarget\b", "цель"), (r"\bearly\b", "начало"),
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
    # 'Feb 17-23, 2026' / 'June 5-13, 2025' -> '17-23 февраля 2026 г.'
    s = re.sub(r"\b%s (\d{1,2})-(\d{1,2}), (\d{4})\b" % _MON_RX,
               lambda m: "%s-%s %s %s%sг." % (m.group(2), m.group(3), RU_MON_GEN[_MON_KEYS[m.group(1)]], m.group(4), NB), s)
    s = re.sub(r"\bacquired %s (\d{4})\b" % _MON_RX, lambda m: "приобретено в %s %s%sг." % (RU_MON_PREP[_MON_KEYS[m.group(1)]], m.group(2), NB), s)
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


# our own descriptive words inside entity / publisher / "who" names; the names themselves stay as published
QUAL_RU = (
    (r"\(techno-economic assessment, commissioned by GFI and others\)", "(технико-экономическая оценка по заказу GFI и других)"),
    (r"\(techno-economic assessment\)", "(технико-экономическая оценка)"),
    (r"\(independent techno-economic analysis\)", "(независимый технико-экономический анализ)"),
    (r"\(Nature Food; authors from industry and academia\)", "(Nature Food; авторы из промышленности и науки)"),
    (r"\(committee review of DoD SBIR/STTR\)", "(обзор комитетом программ DoD SBIR/STTR)"),
    (r"\(clinical practice guideline panel\)", "(группа по клиническим рекомендациям)"),
    (r"\(annual report risk factors\)", "(годовой отчёт, факторы риска)"),
    (r"\(year-end report\)", "(отчёт по итогам года)"),
    (r"\(own risk factors, 10-K FY2025\)", "(собственные факторы риска, 10-K FY2025)"),
    (r"\(S-1/A prospectus, risk factors\)", "(проспект S-1/A, факторы риска)"),
    (r"\(S-1/A prospectus\)", "(проспект S-1/A)"),
    (r"\(S-1/A risk factor\)", "(S-1/A, фактор риска)"),
    (r"\(S-1/A\)", "(S-1/A)"),
    (r"\bwarning letter to\b", "письмо-предупреждение компании"),
    (r"\bcloseout letter to\b", "письмо о закрытии дела компании"),
    (r"\(Direct Help, English\)", "(Direct Help, на английском)"),
    (r"\(attributed to Statista\)", "(приписано Statista)"),
    (r"\(with PwC\)", "(совместно с PwC)"),
    (r"\(via European Ombudsman\)", "(через Европейского омбудсмена)"),
    (r"\(now Novonesis\)", "(ныне Novonesis)"),
    (r"\(ex-3M Health Care\)", "(бывш. 3M Health Care)"),
    (r"\(all components\)", "(все составляющие)"),
    (r"\(Australia and New Zealand\)", "(Австралия и Новая Зеландия)"),
    (r"\(Kazakhstan\)", "(Казахстан)"),
    (r"\(SEC filing\)", "(документ SEC)"),
    (r"\(filed group accounts\)", "(поданная консолидированная отчётность)"),
    (r"\(reply to European Ombudsman, case (\d+/\d+)\)", r"(ответ Европейскому омбудсмену, дело \1)"),
    (r"\(HCT/P small entity compliance guide\)", "(руководство по соблюдению HCT/P для малых организаций)"),
    (r"/ structure-function claims page", "/ страница о заявлениях о структуре и функции"),
    (r"^GFI / cultivated meat sector$", "GFI / сектор клеточного мяса"),
    (r"^Smart Ranking Q3 2026 report$", "Smart Ranking, отчёт за 3 кв. 2026"),
    (r"\(Smart Ranking top-10\)", "(топ-10 Smart Ranking)"),
    (r"; ex-Mycorena\)", "; бывш. Mycorena)"),
    (r"\bSearch-engine summary attributed to ", "Сводка поисковой системы со ссылкой на "),
    (r"\(GVR page not read\)", "(страница GVR не прочитана)"),
)

PUB_RU = ((r"\(citing ", "(со ссылкой на "), (r"\(search-engine summary\)", "(по сводке поисковой системы)"),
          (r"\(via search-result summary\)", "(по сводке результатов поиска)"),
          (r"\(search-result summary\)", "(сводка результатов поиска)"), (r"\(company blog\)", "(блог компании)"),
          (r"\(reporting SFA guidance\)", "(о руководстве SFA)"), (r"\(reprint\)", "(перепечатка)"),
          (r"\(Prospects Group data blog\)", "(блог Prospects Group)"),
          (r"\(institutional APC cost data\)", "(данные о затратах учреждений на APC)"), (r"\(KZ route\)", "(маршрут КЗ)"), (r"\(press release\)", "(пресс-релиз)")) + QUAL_RU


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
    c.add(text(round(x, 1), round(y, 1), loc(s), size, fill, anchor, weight, spacing, box))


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


_ID_ONE = r"(?:R\d+-[PGV]?\d{2,4}|[CDSA]\d{2})"
_ID_LIST = _ID_ONE + r"(?:\s*(?:,\s*|…|–|-)\s*" + _ID_ONE + r")*"
DESC_MARK = "\x00desc"      # a footer entry that is not drawn: its text goes into the figure's <desc>


def short_source(text, lang, width, size=FS_MIN, max_lines=None):
    """One short muted source line for inside the picture: the publishers / registers of the full caption without
    the row-id lists, cut to the line width with 'and others'; the full caption and the status counts go to <desc>.
    A desktop figure gets one line; a phone figure (width under 600) may take two."""
    if max_lines is None:
        max_lines = 1 if width >= 600 else 2
    fits = lambda t: len(wrap(t, size, width)) <= max_lines
    head, ret = ("Source: ", "; retrieved ") if lang == "en" else ("Источник: ", "; получено ")
    body = text[len(head):] if text.startswith(head) else text
    date = ""
    if ret in body:
        body, date = body.rsplit(ret, 1)
        date = date.rstrip(".")
    body = re.sub(r"\s*\((?:[^()]|\([^()]*\))*" + _ID_ONE + r"(?:[^()]|\([^()]*\))*\)", "", body)
    body = re.sub(r"\s*(?:player |claim |gap )?(?:rows|ids|строки|id)\s+" + _ID_LIST, "", body)
    body = re.sub(r",?\s*" + _ID_LIST, "", body).replace(", (", " (")
    body = re.sub(r"\s*\((?:all|все) [^()]*\)|,\s*(?:all|все) \d[^;()]*", "", body)     # 'all 2,600 verdict rows': counts stay in <desc>
    body = re.sub(r"(\S)\(", r"\1 (", body)
    segs = []
    for seg in body.split("; "):
        seg = re.sub(r"\s*\([^()]*\d[^()]*\)", "", seg).strip(" ,")      # '(SEC Form S-1/A)', '(IF10349)': no stray numbers
        if seg and seg not in segs and not re.search(r"\d", seg):
            segs.append(seg)
    tail = (ret + date + ".") if date else "."
    more = " and others" if lang == "en" else " и другие"      # no count: the line carries no number of its own
    for k in range(len(segs), 0, -1):
        s = head + "; ".join(segs[:k]) + (more if k < len(segs) else "") + tail
        if fits(s):
            return s
    s = head + ("register rows listed in the figure description" if lang == "en" else "строки реестров \u2013 в описании рисунка") + tail
    if fits(s):
        return s
    return head + ("see the figure description" if lang == "en" else "в описании рисунка") + tail


def footer_lines(cap, status, lang):
    """The picture keeps one short source line; the full caption (publishers, row ids) and the status line are
    written into the figure description instead (tools/mobile_pictures.py shows it under the figure on the page)."""
    full = cap[lang] if isinstance(cap, dict) else cap
    return [(ln, MUTED, 400) for ln in wrap(short_source(full, lang, W - 48), FS_MIN, W - 48)] + \
        [(DESC_MARK, "%s %s" % (full, status), None)]


def foot_h(lines):
    return 14 + 21 * len([ln for ln in lines if ln[0] != DESC_MARK]) + 10


def add_to_desc(c, s):
    """Append `s` to the <desc> of canvas `c` (written by svg_open as its first fragment)."""
    head = c.o[0]
    i = head.index("</desc>")
    c.o[0] = head[:i] + " " + esc(s) + head[i:]


def draw_footer(c, ytop, lines):
    line(c, 24, ytop, W - 24, ytop, LINE, 1, 0.9)
    y = ytop + 24
    for s, col, wgt in lines:
        if s == DESC_MARK:
            add_to_desc(c, col)
            continue
        put(c, 24, y, s, FS_MIN, col, "start", wgt, box=W - 48)
        y += 21


def make_canvas(H, title, sub, tag, desc):
    tag_w = text_width(tag, FS_KICKER, True)
    fit(title, 26, W - 24 - 24 - max(tag_w, 200) - 32, True)    # the title may run up to the tag, 32 units clear
    c = Canvas(W, H, title, desc, heading=title, sub=sub)
    put(c, W - 24, 46, tag, FS_KICKER, TEAL, "end", 700, box=340)
    return c


def manifest_entry(ctx, cap, extra=None):
    e = {"register_ids": list(ctx.ids), "source_caption": {"en": cap["en"], "ru": cap["ru"]}}
    if extra:
        e.update(extra)
    return e


def banner(c, y, s, col=INK):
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
    status = T("Status \u2013 figures counted by their own status: VERIFIED %d, SECONDARY %d, THIRD-PARTY ESTIMATE %d, other %d.",
               "Статус \u2013 цифры сгруппированы по собственному статусу: VERIFIED %d, SECONDARY %d, THIRD-PARTY ESTIMATE %d, прочее %d.") % (
        sum(c["VERIFIED"] for c in cnt.values()), sum(c["SECONDARY"] for c in cnt.values()),
        sum(c["THIRD-PARTY ESTIMATE"] for c in cnt.values()), sum(c["other"] for c in cnt.values()))
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    ver_total = sum(c["VERIFIED"] for c in cnt.values())
    desc = T("Evidence coverage for %d markets: %d register figures in total, of which %d VERIFIED. %s",
             "Покрытие данными по %d рынкам: всего %d цифр в реестре, из них %d со статусом VERIFIED. %s") % (
        n_mk, len(FIG), ver_total, take)
    c = make_canvas(H, T("How much evidence each market has", "Сколько данных собрано по каждому рынку"),
                    T("Register figures per market by status (count; %d in all)", "Цифры реестра по рынкам и статусам (штук; всего %d)") % len(FIG),
                    T("SOURCED FIGURES BY STATUS", "ЦИФРЫ ПО СТАТУСАМ"), desc)
    banner(c, 106, take)
    # legend
    x = 24
    for key, shape, col in CAT:
        oth = ", ".join(sorted({f["status"] for f in FIG.values()} - {k for k, _, _ in CAT}))
        lab = loc("%s: %d" % (sword(key, lang) if key != "other" else T("other (%s)", "прочее (%s)") % oth,
                              sum(cc[key] for cc in cnt.values())))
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
                rect(c, 20, y - 2, W - 40, RH, INK, 0.035, rx=4)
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
               "Основа разная: заявление \u2013 в год; источник \u2013 сумма двух отдельных лет: %s и %s.") % tuple(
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
             "У каждой панели своя шкала. Цифра репозитория \u2013 контуром, цифры из источников \u2013 заливкой.")
    y0 = 100 + 22 + 12
    ch = y0 + sum(ph) + 12 * len(ph)
    cap, status = captions(ctx, lang)
    status = T("Status \u2013 repository claims C01, C02, C04, C06, C17 vs sourced figures; each panel states the source status.",
               "Статус \u2013 заявления репозитория C01, C02, C04, C06, C17 против цифр из источников; статус указан в каждой панели.")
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
        ty = lines_put(c, 44, ty, p["ratio"], LW, FS_SMALL, TEAL, 700) + 2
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


BG_LINE = BG0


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
    status = stat_line("Status \u2013 World Bank monthly averages and its stated causes, by row status: ",
                       "Статус \u2013 месячные средние Всемирного банка и названные им причины, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Monthly cocoa price, World Bank Pink Sheet, %s to %s: %s in %s, peak %s in %s, low after the peak %s in %s, latest %s in %s.",
             "Месячная цена какао, Pink Sheet Всемирного банка, %s \u2013 %s: %s в %s, максимум %s в %s, минимум после пика %s в %s, последнее значение %s в %s.") % (
        mon(per[0], lang), mon(per[-1], lang), usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang),
        usd(itr), mon(per[itr], lang), usd(ilast), mon(per[ilast], lang))
    c = make_canvas(H, T("Cocoa price, monthly average", "Цена какао, месячное среднее"),
                    T("USD per kg, %s to %s" % (mon(per[0], "en"), mon(per[-1], "en")),
                      "Долл. США за кг, %s \u2013 %s" % (mon(per[0], "ru"), mon(per[-1], "ru"))),
                    sword("VERIFIED", lang), desc)
    banner(c, 106, take)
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
        (iaug, "down", "start", VIOLET, "%s: %s" % (mon(per[iaug], lang), usd(iaug)),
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
        put(c, 44, yy, lead, FS_SMALL, TEAL, "start", 700, box=QW)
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
                    sword("SECONDARY", lang).upper(), desc)
    banner(c, 106, take)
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
            low = d["value_text"].lower().startswith(("over ", "more than "))      # a lower bound ("over $25 billion")
            put(c, dx, Y(float(d["value"])) - 20, (">" if low else "") + fnum(d["value"], lang), FS_SMALL, VIOLET, "middle", 800, box=60)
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
    status = stat_line("Status \u2013 research-agency estimates, by row status: ", "Статус \u2013 оценки исследовательских агентств, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("definitions not harmonised", "определения не согласованы")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Where research agencies disagree, 2025 market size estimates on a logarithmic axis. ",
             "Где расходятся исследовательские агентства: оценки рынка 2025 года на логарифмической шкале. ") + "; ".join(
        "%s: %s %s \u2013 %s %s, %s" % (e["name"], e["lo"]["publisher"], money(e["lo"]["value"], e["lo"]["unit"], lang),
                                   e["hi"]["publisher"], money(e["hi"]["value"], e["hi"]["unit"], lang),
                                   times(DER[e["d"]]["value"], lang)) for e in ents) + ". " + take
    c = make_canvas(H, T("Where research agencies disagree", "Где агентства расходятся в оценках"),
                    T("2025 market size, USD billion, log axis; min and max per market", "Размер рынка 2025, млрд $, логарифмическая шкала; мин. и макс."),
                    sword("THIRD-PARTY ESTIMATE", lang), desc)
    banner(c, 106, take)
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
            rect(c, 20, y + 2, W - 40, EH - 4, INK, 0.035, rx=6)
        flag = e["spread"] > SPREAD_RULE
        put(c, 36, y + 26, e["name"], FS_BODY, INK, "start", 700, box=520)
        sp = times(DER[e["d"]]["value"], lang) + " " + T("spread", "разброс") + " (%s)" % e["d"]
        if flag:
            sp += " · " + T("definitions differ", "определения различаются")
        put(c, W - 36, y + 26, sp, FS_SMALL, BLOCKED if flag else MUTED, "end", 800 if flag else 400, box=560)
        cy = y + 48
        xa, xb = X(e["vlo"]), X(e["vhi"])
        line(c, xa, cy, xb, cy, BLOCKED if flag else VIOLET, 3.5, 0.9)
        c.add(glyph("circle", xa, cy, BLOCKED if flag else VIOLET, 7, hollow=True))
        c.add(glyph("circle", xb, cy, BLOCKED if flag else VIOLET, 7))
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
    put(c, 470, ybot + 55, T("red = spread above about %s× (rule of thumb)", "красный цвет \u2013 разброс больше примерно %s× (эмпирическое правило)")
        % fnum(SPREAD_RULE, lang, 0), FS_MIN, BLOCKED, box=W - 494)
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
        ph.append(max(left + 24, right) + 8)        # round 6: the formula is a footnote under the panels
    take = T("Illustration only: outputs follow from the assumptions A01–A03 and registered inputs; no revenue is evidenced yet.",
             "Только иллюстрация: результаты следуют из допущений A01–A03 и зарегистрированных входных данных; выручка не подтверждена.")
    y0 = 96 + block_h(take, W - 48, FS_BODY, 700, 22) + 16
    fn_h = sum(block_h(r["ftxt"], W - 48, FS_MIN) for r in rows) + 8
    ch = y0 + sum(ph) + 12 * len(ph) + fn_h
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
    c = make_canvas(H, T("SCENARIO — not a fact: ASRP revenue lines", "Сценарий — не факт: линии выручки ASRP"),
                    T("Low / base / high; each row has its own linear scale from 0", "Низкий / базовый / высокий; у каждой строки своя шкала от 0"),
                    sword("SCENARIO", lang).upper(), desc)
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
        y += h + 12
    y += 8
    for r in rows:              # footnote: how each output is computed
        y = lines_put(c, 24, y + 4, r["ftxt"], W - 48, FS_MIN, MUTED) - 4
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
    note = T("Repository claim C05: %s per year. Probable origin, R8-049 (%s): %s per year for Scopus, %s \u2013 a different database and period, not comparable with the PubMed counts below.",
             "Заявление репозитория C05: %s в год. Вероятный источник, R8-049 (%s): %s в год по Scopus, %s \u2013 другая база и период, несопоставимо со счётом PubMed ниже.") % (
        pct(c05["value"], lang), sword(r49["status"], lang), pct(r49["value"], lang), r49["period"])
    nh = block_h(note, W - 80, FS_SMALL)
    full = [i for i in range(n) if not partial[i]]
    ipk = max(full, key=lambda i: cnts[i])
    v_at = lambda y: fnum(rows[idx[y[:4]]]["value"], lang, 0)
    # an end-to-end rate over a series that peaked and fell: the takeaway names the peak, not only the rate
    take = T("PubMed records went from %s in %s to %s in %s (D51: %s a year, compound), peaking at %s in %s; %s records in %s–%s.",
             "Записей PubMed: %s в %s и %s в %s (D51: %s в год, сложный процент), максимум \u2013 %s в %s; %s записей за %s–%s.") % (
        v_at(y_start), y_start, v_at(y_end), y_end, pct(d51["value"], lang), fnum(rows[ipk]["value"], lang, 0), years[ipk],
        fnum(d52["value"], lang, 0), y52a, y52b)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    yn = 96 + th + 12
    ytop = yn + nh + 30 + 40
    ybot = ytop + 300
    ch = ybot + 136
    cap, status = captions(ctx, lang)
    status = stat_line("Status \u2013 live PubMed counts will drift; by row status: ", "Статус \u2013 живой счёт PubMed будет меняться; по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("C05 is a repository claim", "C05 \u2013 заявление репозитория")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("PubMed records for lucid dream* per year. %s Last year %s is partial. Claim C05 %s per year is not comparable.",
             "Записи PubMed по lucid dream* по годам. %s Последний год %s неполный. Заявление C05 %s в год несопоставимо.") % (
        take, rows[-1]["period"][:4], pct(c05["value"], lang))
    c = make_canvas(H, T("Lucid-dream research output", "Научные публикации об осознанных сновидениях"),
                    T("PubMed records per year for “lucid dream*” (count)", "Записи PubMed в год по «lucid dream*» (штук)"),
                    sword("VERIFIED", lang), desc)
    c.add(HATCH_DEF)
    banner(c, 106, take)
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
        pct(d51["value"], lang), y_start, y_end), TEAL)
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
# Russian wording for round-3 register texts drawn in the figures, until MARKET_TRANSLATIONS_RU.csv carries them
# (wording only: no numbers; MARKET_TRANSLATIONS_RU.csv wins when it has the pair)
RU_EXTRA = {
    ("R19-008", "metric"): "Pod 6, цена по прайсу, чехол на всю кровать (стандарт)",
    ("R19-009", "metric"): "цена членства WHOOP One (с устройством WHOOP 5.0)",
    ("R19-010", "metric"): "цена членства WHOOP Peak",
    ("R19-011", "metric"): "цена членства WHOOP Life (устройство WHOOP MG)",
    ("R19-018", "metric"): "наушники Neurable One с ЭЭГ, цена по прайсу",
    ("R19-027", "metric"): "Muse S Athena, только повязка, цена по прайсу",
    ("R19-028", "metric"): "Muse S Athena + 1 год Premium, цена комплекта",
    ("R19-029", "metric"): "Muse 2, начальная цена (таблица сравнения)",
    ("R19-030", "metric"): "Apollo + 1 год членства SmartVibes AI, обычная цена",
    ("R19-031", "metric"): "носимое PEMF-устройство NeoRhythm, цена по прайсу",
    ("R19-032", "metric"): "повязка Prophetic Dual, цена по прайсу",
    ("R19-033", "metric"): "повязка Prophetic Phase, цена по прайсу",
    ("R20-1296", "metric"): "цена подписки (в месяц)",
    ("R20-1297", "metric"): "цена подписки (в год)",
    ("R28-050", "metric"): "цена продажи (акция / обычная)",
    ("R27-002", "metric"): "денежная цена покупки Abcam",
    ("R20-1301", "metric"): "цена покупки (заголовочная, с ожидаемыми налоговыми выгодами)",
    ("R20-1299", "metric"): "цена покупки (заголовочная, с налоговыми активами)",
    ("R20-1307", "metric"): "стоимость 100% компании (до)",
    ("R20-1310", "metric"): "цена покупки",
    ("R27-001", "metric"): "вознаграждение за покупку LesserEvil",
    ("R20-1397", "metric"): "цена покупки почти всех активов в процедуре Chapter 11",
    ("R20-1305", "metric"): "цена покупки",
    ("R20-1304", "metric"): "цена покупки для целей учёта",
    ("R20-1403", "metric"): "цена продажи доли dsm-firmenich в альянсе",
    ("R28-051", "metric"): "цена продажи (акция / обычная)",
}


def reg_text(rid, field, lang):
    """A register text cell (metric / fact / claim) in the figure language; RU from MARKET_TRANSLATIONS_RU.csv,
    falling back to the register's English text (reported at the end of the run) when no translation exists yet."""
    if lang == "en":
        return TABLE_OF_ID(rid)[rid][field]
    if (rid, field) not in TR and (rid, field) in RU_EXTRA:
        return RU_EXTRA[(rid, field)]
    if (rid, field) not in TR:
        RU_FALLBACK.add((rid, field))
        return TABLE_OF_ID(rid)[rid][field]
    return ru_norm(TR[(rid, field)])


ENT_RU = ((r"\bUS adults\b", "взрослые США"), (r"\bUK adults\b", "взрослые Великобритании"), (r"\banalysis in\b", "анализ в"),
          (r"\bmeta-analysis\b", "метаанализ"), (r"\bstudies\b", "исследований"), (r"\bvia\b", "через"), (r"\bwave (\d+)\b", r"волна \1"),
          (r"\(US shop\)", "(магазин в США)"), (r"\(online crystal dealer\)", "(онлайн-дилер кристаллов)"),
          (r"\(ultrasonic dream headband\)", "(ультразвуковая повязка для сна)"), (r"\(gold finish\)", "(золотое покрытие)"),
          (r"^Hapbee neckband$", "Hapbee, шейная повязка"), (r"^Hapbee sleep pad$", "Hapbee, накладка для сна"),
          (r"^Sens\.ai membership", "Членство Sens.ai"), (r"\b2nd gen\b", "2-е поколение"),
          (r"^ICMR \(ex GfK-Rus\) retail panel: Russia smart watches and fitness bands$",
           "ICMR (бывш. GfK-Rus), розничная панель: умные часы и фитнес-браслеты в России"),
          (r"^(.+?) / (\S+) (.+) stake$", r"\1 / доля \2 в \3")) + QUAL_RU


def ent_ru(s, lang):
    """A register entity name in the figure language: names stay as published, our descriptive words are translated."""
    if lang == "en":
        return s
    for a, b in ENT_RU:
        s = re.sub(a, b, s)
    return s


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
    if u in ("USD per year", "EUR per year"):
        return pre + fmt_row(dict(r, unit=u.split(" ")[0]), lang, False) + ("/yr" if lang == "en" else NB + "в год")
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
            y = lines_put(c, x0, y + 10, it["note"], inner, FS_MIN, TEAL, 700) - 4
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
    return dict(t="bar", label=label if label is not None else ent_ru(r["entity"], lang), sub=sub + sub_extra,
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
    return dict(t="fact", label=label or ent_ru(r["entity"], lang), txt=txt, sub=sub_of(r, lang, True), col=col)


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
    status = stat_line("Status \u2013 headline figure of each market, by its own status: ",
                       "Статус \u2013 заголовочная цифра каждого рынка по её собственному статусу: ", [x["f"]["id"] for x in with_f], lang,
                       [T("no figure: gap rows %s", "нет цифры: строки пробелов %s") % idspan(sum((x["gap"] for x in nomark), []))] if nomark else None)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Headline figure of each of %d markets as registered: ", "Заголовочная цифра каждого из %d рынков по реестру: ") % n_all + "; ".join(
        "%s %s (%s, %s)" % (nm(x["m"]), fmt_row(x["f"], lang), BASIS_WORDS[x["f"]["basis"]][0 if lang == "en" else 1],
                            sword(x["f"]["status"], lang)) for x in with_f) + ". " + take
    c = make_canvas(H, T("One headline figure per market", "Одна заголовочная цифра на рынок"),
                    T("As registered; kinds of number differ, no bars", "По реестру; виды цифр разные, столбцов нет"),
                    T("ANCHOR FIGURES", "ОПОРНЫЕ ЦИФРЫ"), desc)
    banner(c, 106, take)
    hd = lambda x, s, anc="start": put(c, x, y_col + 12, s, FS_MIN, MUTED, anc, 400, box=230)
    put(c, cols["name"], y_col + 12, T("market (bold = core tier)", "рынок (жирным \u2013 уровень «ядро»)"), FS_MIN, MUTED, box=NW)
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
                rect(c, 20, y - 3, W - 40, RH, INK, 0.035, rx=4)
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
                put(c, cols["fig_r"], y + 17, T("no sourced size", "нет размера"), FS_SMALL, PLANNED, "end", 800, box=170)
                put(c, cols["kind"], y + 17, x["kind_l"][0], FS_SMALL, PLANNED, box=KW)
                put(c, cols["per"], y + 17, "—", FS_SMALL, MUTED, box=PW)
                put(c, cols["stat"] + 20, y + 17, idspan(x["gap"]), FS_SMALL, PLANNED, box=200)
            y += RH
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 8b. cultured meat (GFI)
def fig_cultured(lang):
    """Round 2 (2026-12-21): three tables (money and companies, where it may be sold, modelled cost); tools/market_tables.py."""
    import market_tables as mt
    return mt.desktop(mt.cultured(lang))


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
                 note=T("Midpoint vs 2025: %s (%s)", "Середина к 2025: %s (%s)") % (pct(d["value"], lang, True), d["id"]))
        cmp_ += [a, b]
    # round-2 redesign (2026-12-21): three panels - leaders' segments, two makers' own 2026 guidance, agency estimates;
    # Moelnlycke, Coloplast and Medicare rows stay on the market page and in the CSV
    agency = sorted([bar_item(ctx, rid, lang, label=g(rid)["entity"], kind="solid") for rid in ("R11-015", "R11-018", "R11-021")],
                    key=lambda b: -b["val"])
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    rows = [[P(1, T("Leaders' wound-care segments", "Сегменты лидеров по уходу за ранами"),
               T("USD million; FY2025; linear scale from 0", "млн $; 2025 ф. г.; линейная шкала от 0"), seg),
             P(1, T("Two makers guide 2026 down", "Два производителя ждут спада в 2026"),
               T("USD million; whole-company revenue and own guidance; own scale", "млн $; выручка компании и её прогноз; своя шкала"), cmp_),
             P(1, T("Agency estimates of the advanced market", "Оценки агентств: рынок современных средств"),
               T("USD billion; estimates for 2024 and 2025; own scale", "млрд $; оценки на 2024 и 2025 год; своя шкала"), agency)]]
    ag_lo, ag_hi = min(agency, key=lambda b: b["val"]), max(agency, key=lambda b: b["val"])
    take = T("The largest wound-care segment is %s %s; Organogenesis and MiMedx guide 2026 revenue %s and %s below 2025 (%s, %s); "
             "agencies put the advanced market at %s to %s - estimates, not a sum of the panels.",
             "Крупнейший сегмент по уходу за ранами - %s, %s; Organogenesis и MiMedx ждут выручку 2026 года на %s и %s ниже 2025-го (%s, %s); "
             "агентства оценивают рынок современных средств в %s - %s - это оценки, а не сумма панелей.") % (
        seg[0]["label"], seg[0]["txt"], pct(str(abs(float(d33["value"]))), lang), pct(str(abs(float(d34["value"]))), lang), "D33", "D34",
        ag_lo["txt"], ag_hi["txt"])
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D33", "D34"], lang)])
    return figure_frame(lang, T("Wound care: leaders' revenue, guidance and estimates", "Уход за ранами: выручка лидеров, прогнозы и оценки"),
                        T("Segments, guidance and agency estimates; panels are never summed", "Сегменты, прогнозы и оценки агентств; панели не суммируются"),
                        T("NOT A MARKET TOTAL", "НЕ РАЗМЕР РЫНКА"), take, INK, rows, ctx, status)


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
                               "и заканчиваются в разные финансовые годы."), col=TEAL, w=700)]
    rows = [[P(1, T("Journals with no publication fee", "Журналы без платы за публикацию"), T("share of journals; full bar = all indexed journals", "доля журналов; полный столбец - все журналы в индексе"), share),
             P(1, T("APC price, USD", "Цена APC, долл. США"), T("USD per article; linear scale from 0", "долл. США за статью; линейная шкала от 0"), usd)],
            [P(1, T("APC price, CHF", "Цена APC, швейц. франки"), T("CHF per article; one journal's list price", "CHF за статью; прайс одного журнала"), chf),
             P(1, T("Average APC actually paid, EUR", "Средний фактически уплаченный APC, евро"), T("EUR per article; institutions reporting to OpenAPC", "евро за статью; организации, сообщающие в OpenAPC"), eur),
             P(1, T("Publisher segment revenue, GBP", "Выручка издательского сегмента, фунты"), T("GBP million; one segment, one fiscal year", "млн £; один сегмент, один финансовый год"), rev[:1])],
            [P(1, T("Publisher segment revenue, EUR", "Выручка издательского сегмента, евро"), T("EUR million; one segment, one fiscal year", "млн €; один сегмент, один финансовый год"), rev[1:2]),
             P(1, T("Publisher segment revenue, USD", "Выручка издательского сегмента, долл. США"), T("USD million; one segment, one fiscal year", "млн $; один сегмент, один финансовый год"), rev[2:]),
             P(1, T("How to read this figure", "Как читать этот рисунок"), T("scope", "границы"), note, TEAL)]]
    take = T("%s of DOAJ journals charge no APC (D39); the average APC actually paid in OpenAPC is %s (D40); USD APC prices in the sources run from %s to %s.",
             "%s журналов DOAJ не берут APC (D39); средний фактически уплаченный APC в OpenAPC - %s (D40); цены APC в долларах в источниках - от %s до %s.") % (
        pct(d39["value"], lang), eur[0]["txt"], usd[-1]["txt"], usd[0]["txt"])
    status = stat_line("Status - ", "Статус - ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D39", "D40"], lang)])
    return figure_frame(lang, T("Scholarly publishing: fees, prices and publisher revenue", "Научное издательство: APC, цены, выручка"),
                        T("Panels by unit and currency; nothing is converted or summed", "Панели по единицам и валютам; ничего не пересчитано"),
                        sword("VERIFIED", lang).upper(), take, INK, rows, ctx, status)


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
        pts.append(dict(id=rid, kind="src", m=float(r["value"]) * to_m[r["unit"]], label=ent_ru(r["entity"], lang), txt=fmt_row(r, lang),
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
    # round 2 (2026-12-21): per-award limits, euro lines and the DIANA count in one table under the axis (never on it);
    # the SBIR ownership rule moved to market-regulatory-gates (R11-003, R11-004)
    import market_tables as mt
    caps = mt.defense_caps(ctx, lang)
    y_pan = ybot + 70
    ch = y_pan + mt.d_section_h(caps) + 12
    cap, status = captions(ctx, lang)
    status = stat_line("Status \u2013 per row, the marker shape and the word: ", "Статус \u2013 у каждой строки форма маркера и слово: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D29"], lang), T("C17: REPOSITORY CLAIM, hollow dashed", "C17: REPOSITORY CLAIM, пунктирный контур")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Defense and related budget lines on a logarithmic axis: ", "Оборонные и смежные бюджетные строки на логарифмической оси: ") + "; ".join(
        "%s %s (%s, %s)" % (p["label"], p["txt"], p["id"], p["st"]) for p in pts) + ". " + take
    c = make_canvas(H, T("Defense R&D: budget lines on a log axis", "Оборонные НИОКР: бюджеты, лог. шкала"),
                    T("USD, logarithmic axis: each gridline is 10 times the previous", "Логарифмическая ось: линия сетки = в 10 раз больше предыдущей"),
                    T("LOG AXIS", "ЛОГ. ШКАЛА"), desc)
    banner(c, 106, take)
    # legend
    lx = 24
    for shp, col, hol, lab in (("circle", GREEN, False, sword("VERIFIED", lang)), ("square", AMBER, False, sword("SECONDARY", lang)),
                               ("diamond", AMBER, True, T("sum of SECONDARY rows", "сумма вторичных строк"))):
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
            rect(c, 20, y - 2, W - 40, h, INK, 0.035, rx=4)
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
    mt.d_section(c, y_pan, caps)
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
WEAR_MARKETS = ("cognitive_wearables_crystals", "sleep_dream_economy")
NOT_A_DEVICE = re.compile(r"\b(fees?|tickets?|registration|conference|courses?)\b", re.I)


def wear_kind(r):
    """What a price row is: 'device' / 'crystal' (one-off USD price), 'recurring' (a membership billed per month or
    year, wearables market only), 'other_cur' (a one-off price in another currency: named, never converted), or None."""
    if r["basis"] != "price" or not r["value"] or r["market_id"] not in WEAR_MARKETS:
        return None
    u, txt, met = r["unit"], r["entity"] + " " + r["metric"], r["metric"].lower()
    if NOT_A_DEVICE.search(txt):
        return None
    if re.search(r"\bper (month|year)\b", u):
        return "recurring" if r["market_id"] == "cognitive_wearables_crystals" else None
    if "membership" in met and "+" not in met and "bundle" not in met:
        return None                     # a membership on its own, not the price of a device
    if u != "USD":
        return "other_cur" if re.match(r"^[A-Z]{3}$", u) else None     # a commission in % is not a price tag
    return "crystal" if "crystal" in r["entity"].lower() else "device"


def merge_same_price(rows):
    """Rows of one product at one price read from two pages become one group (equal value, shared brand word)."""
    words = lambda r: {w for w in re.findall(r"[a-z]{4,}", r["entity"].lower())}
    groups = []
    for r in sorted(rows, key=lambda r: (rround(r["id"]), r["id"])):
        for gp in groups:
            if gp[0]["value"] == r["value"] and words(gp[0]) & words(r):
                gp.append(r)
                break
        else:
            groups.append([r])
    return groups


def rround(rid):
    m = re.match(r"R(\d+)-", rid)
    return int(m.group(1)) if m else 0


def fig_wearables(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    # rows are selected by what they are (a one-off USD price of a device, a crystal, or a recurring membership),
    # not by id: fees, tickets, courses and memberships on their own are left out; other currencies are named, not drawn
    kinds = {}
    for r in FIG.values():
        k = wear_kind(r)
        if k:
            kinds.setdefault(k, []).append(r)
    monthly = [r for r in kinds.get("recurring", []) if r["unit"].endswith(" per month")]
    yearly = [r for r in kinds.get("recurring", []) if r["unit"].endswith(" per year")]
    crystal = kinds.get("crystal", [])
    devices = merge_same_price(kinds.get("device", []))
    if not devices or not crystal:
        raise SystemExit("no device or crystal price rows for the wearables figure")
    c09, d28, oura = g("C09"), g("D28"), g("R5-032")
    d66, d67 = g("D66"), g("D67")

    def hb(rs, label=None):
        rs = rs if isinstance(rs, list) else [rs]
        r = rs[0]
        for x in rs:
            g(x["id"])
        sub = sub_of(r, lang, True, 220)
        if lang == "ru":                    # '16.6 lb' inside a Russian metric: decimal comma, unit in Russian
            sub = re.sub(r"(\d+)\.(\d+) lb\b", r"\1,\2 фунта", sub)
        if len(rs) > 1:                     # the same product at the same price on two pages: one bar, both ids
            sub = sub.replace(r["id"], ", ".join(x["id"] for x in rs), 1)
        lab = label or ent_ru(r["entity"], lang)
        sale = None
        if "list price" not in r["metric"].lower():
            if re.search(r"\bsale\b", r["metric"] + " " + r["period"], re.I):
                sale = T("sale price", "цена распродажи")
            elif re.search(r"\bpromo", r["metric"] + " " + r["period"], re.I):
                sale = T("promotional price", "акционная цена")
        if "+" in r["metric"] or ("bundle" in r["metric"].lower() and "membership" in r["metric"].lower()):
            lab += T(" (bundle with membership)", " (комплект с членством)")
        if r["market_id"] != "cognitive_wearables_crystals":
            lab += T(" · sleep market", " · рынок сна")
        if sale:
            lab += " · " + sale
        return dict(t="hbar", label=lab, sub=sub, val=float(r["value"]), txt=fmt_row(r, lang), kind="solid", sale=sale, id=r["id"])
    # round-2 redesign (2026-12-21): the stated price against five anchors on one USD scale (the three price rows the
    # derived multiples use, and the lowest and highest crystal list price), plus one revenue panel; the other price
    # rows stay on the market page and in the CSV
    claim_item = dict(t="hbar", label=T("DAAT Crystal, stated by the repository", "DAAT Crystal, цена из репозитория"),
                      sub=T("C09 · REPOSITORY CLAIM · not a market price", "C09 · REPOSITORY CLAIM · не рыночная цена"),
                      val=float(c09["value"]), txt=plain_money(float(c09["value"]), "$", lang), kind="hollow")
    mult = {"R5-032": d28, "R12-004": d66, "R12-007": d67}
    anchors = []
    for rid in ("R5-032", "R12-004", "R12-007"):
        b = hb(FIG[rid], label=T("Oura Ring 5", "Oura Ring 5") if rid == "R5-032" else None)
        b["sub"] = "%s · %s · %s" % (rid, sword(FIG[rid]["status"], lang), T("claim = %s this price (%s)", "заявление = %s этой цены (%s)") % (
            times(mult[rid]["value"], lang), mult[rid]["id"]))
        anchors.append(b)
    cry = sorted(crystal, key=lambda r: float(r["value"]))
    for r in (cry[0], cry[-1]):
        b = hb(r)
        b["label"] = T("Quartz crystal, dealer list price", "Кристалл кварца, прайс дилера") + (" (%s)" % T("lowest", "минимум") if r is cry[0] else " (%s)" % T("highest", "максимум"))
        b["sub"] = "%s · %s" % (r["id"], sword(r["status"], lang))
        anchors.append(b)
    dev_items = sorted(anchors + [claim_item], key=lambda b: -b["val"])
    d64 = g("D64")
    out = [bar_item(ctx, "R12-015", lang, label=T("Fiscal 2024", "Фискальный 2024")),
           bar_item(ctx, "R12-014", lang, label=T("Fiscal 2025", "Фискальный 2025"))]
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    rows = [[P(2, T("Price per unit: the claim against five anchors", "Цена за единицу: заявление и пять ориентиров"),
               T("USD; list prices; linear scale from 0; dashed outline = the repository's stated price", "долл. США; цены по прайсу; линейная шкала от 0; пунктир - цена, заявленная репозиторием"), dev_items),
             P(1, T("Oura revenue: the market leader's scale", "Выручка Oura: масштаб лидера"),
               T("USD million; Oura Inc. filing; growth %s (D64)", "млн $; отчётность Oura Inc.; рост %s (D64)") % pct(d64["value"], lang, True), out)]]
    for row_ in rows:                       # a wrapped line neither starts nor ends with "·": the separator is dropped at a break
        for pn_ in row_:
            for it_ in pn_["items"]:
                for k_ in ("label", "sub", "note"):
                    if it_.get(k_):
                        it_[k_] = it_[k_].replace(" · ", SEPM)
    take = T("The repository's stated DAAT Crystal price of %s is %s an Oura Ring 5 (%s, D28) and %s a Sens.ai headset (D66), "
             "below a Healy Pro (%s, D67) and inside the dealer crystal range of %s to %s.",
             "Заявленная репозиторием цена DAAT Crystal %s - это %s от Oura Ring 5 (%s, D28) и %s от гарнитуры Sens.ai (D66), "
             "ниже Healy Pro (%s, D67) и внутри диапазона кристаллов у дилера: от %s до %s.") % (
        plain_money(float(c09["value"]), "$", lang), times(d28["value"], lang), fmt_row(oura, lang), times(d66["value"], lang), times(d67["value"], lang),
        fmt_row(cry[0], lang), fmt_row(cry[-1], lang))
    status = stat_line("Status - ", "Статус - ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("C09: REPOSITORY CLAIM (owner-stated)", "C09: REPOSITORY CLAIM (названо владельцем)"),
                        T("D28, D66, D67: derived from C09 and a price row", "D28, D66, D67: расчёт по C09 и строке цены"), der_note(["D64"], lang)])
    return figure_frame(lang, T("Wearables: price tags and the DAAT Crystal claim", "Носимые устройства: ценники и цена DAAT Crystal"),
                        T("Prices and revenues in separate panels; never one scale", "Цены и выручка в отдельных панелях; общей шкалы нет"),
                        T("PRICES VS CLAIM", "ЦЕНЫ И ЗАЯВЛЕНИЕ"), take, INK, rows, ctx, status)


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


OUT_LABEL = {"profitable": ("profitable", "прибыльна"), "loss_making": ("loss-making", "убыточна"),
             "bankrupt_or_ch11": ("bankrupt or Chapter 11", "банкротство или Chapter 11"), "acquired": ("acquired", "приобретена"),
             "restructuring": ("restructuring", "реструктуризация"), "write_down": ("write-down", "списание активов"),
             "wound_down": ("wound down", "деятельность свёрнута"), "operating_no_accounts": ("operating, no accounts", "работает, отчётности нет"),
             "acquisition_agreed": ("acquisition agreed", "сделка о приобретении согласована"), "unknown": ("unknown", "неизвестен")}
_ENUM_RE = re.compile(r"\b(outcome|результат) (%s)\b" % "|".join(OUT_LABEL))


def enum_text(s, lang):
    """A raw outcome enum inside a register text ("outcome loss_making") is shown as a word, never as the code."""
    return _ENUM_RE.sub(lambda m: "%s%s %s" % (m.group(1), "" if lang == "en" else ":", OUT_LABEL[m.group(2)][lang != "en"]), s)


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
        fact = enum_text(reg_text(p["id"], "fact", lang), lang)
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


TGT_COUNT_FMT = "%s %d"     # a status word or label and its count, joined by a no-break space
# one row per company (round-2 redesign, 2026-12-21): the rows of one company from several research rounds are
# merged; its state is the latest row that is not UNKNOWN; a flag (gap CONTRADICTED / UNCONFIRMED, or a changed
# state) is shown as glyph + word. The fact is cut once, at the phone width, so desktop and phone show the same text.
_TGT_WRAP = wrap            # the desktop wrap, kept: the phone build swaps `wrap`, the cut must not change with it
TGT_FACT_W = 410
TGT_FLAG = {"CONTRADICTED": (BLOCKED, ("contradicted", "опровергнуто")),
            "UNCONFIRMED": (PLANNED, ("unconfirmed", "не подтверждено")),
            "changed": (TEAL, ("state changed", "состояние изменилось"))}
TGT_SEV = ["CONTRADICTED", "UNCONFIRMED", "changed"]
TGT_ST_ORDER = ["VERIFIED", "SECONDARY", "UNKNOWN"]


def tgt_words(name):
    return set(re.findall(r"[^\W\d_][\w\-]{2,}", name.lower()))


def tgt_first(name):
    m = re.search(r"[^\W\d_][\w\-]*", name.lower())
    return m.group(0) if m else name.lower()


def tgt_cut(s, n):
    """The text whole when it fits n lines at TGT_FACT_W, else cut at a sentence or clause end (never reworded)."""
    fitn = lambda t: len(_TGT_WRAP(t, FS_MIN, TGT_FACT_W)) <= n
    if fitn(s):
        return s
    for comma in (False, True):
        ok = [k for k in sentence_cuts(s, comma) if fitn(cut_end(s[:k]))]
        if ok:
            return cut_end(s[:max(ok)])
    return None


# round 8: plain words on the figure for tool jargon in the register facts (the register keeps its audit wording);
# every pair must match, so a reworded register row fails the build instead of silently keeping the jargon
TGT_PLAIN = {
    "R3-P01": {"en": [(" per search excerpt)", ", per a search result)"),
                      ("; chr-hansen.com sits behind a Cloudflare challenge (HTTP 403 to curl).",
                       "; chr-hansen.com blocks automated reading, so it could not be checked directly.")],
               "ru": [("по выдержке из поиска", "по результату поиска"),
                      ("; chr-hansen.com закрыт проверкой Cloudflare (HTTP 403 для curl).",
                       "; сайт chr-hansen.com не открывается для автоматического чтения, проверить напрямую нельзя.")]},
    "R3-P04": {"en": [("NHS is being", "Nestl\u00e9 Health Science is being"), ("; NHS CEO leaving", "; its CEO is leaving the")],
               "ru": [("NHS интегрируется", "Nestl\u00e9 Health Science интегрируется"), ("; CEO NHS покидает", "; её CEO покидает")]},
    "R11-P01": {"en": [("darpa.mil unreachable here, FY2026 enacted/FY2027 request only via search summary [R11-007, R11-008].",
                        "darpa.mil could not be opened; the FY2026 budget and the FY2027 request come only from search results.")],
                "ru": [("darpa.mil здесь недоступен", "сайт darpa.mil не открылся"),
                       ("только по сводке поиска [R11-007, R11-008].", "известны только из результатов поиска.")]},
}


def tgt_plain(rid, s, lg):
    for a, b in TGT_PLAIN.get(rid, {}).get(lg, []):
        if a not in s:
            raise SystemExit("TGT_PLAIN: %r not in the %s fact of %s: update the pair" % (a, lg, rid))
        s = s.replace(a, b)
    return s


def tgt_fact(rid):
    """(EN, RU) fact of a row, whole (round 6: a cut fact read as a broken sentence; every fact is at most 5 lines)."""
    full = {lg: tgt_plain(rid, enum_text(reg_text(rid, "fact", lg), lg), lg) for lg in LANGS}
    for lg, s in full.items():
        if len(_TGT_WRAP(s, FS_MIN, TGT_FACT_W)) > 6:
            raise SystemExit("target fact of %s is longer than 6 lines (%s): shorten it in the register" % (rid, lg))
    return full


def target_groups(ctx, lang):
    """[{m, name, rows, rep, flags, fact, ids}]: one entry per company and market, markets in register order."""
    allrows = target_rows(ctx, lang)
    groups = []
    for x in allrows:
        nm = x["p"]["player"]
        for gp in groups:
            if gp["m"] == x["p"]["market_id"] and any(tgt_first(nm) in tgt_words(y["p"]["player"]) or
                                                      tgt_first(y["p"]["player"]) in tgt_words(nm) for y in gp["rows"]):
                gp["rows"].append(x)
                break
        else:
            groups.append(dict(m=x["p"]["market_id"], name=nm, rows=[x]))
    for gp in groups:
        rs = sorted(gp["rows"], key=lambda x: (-rround(x["p"]["id"]), x["p"]["id"]))
        gp["rep"] = ([x for x in rs if x["p"]["status"] != "UNKNOWN"] or rs)[0]["p"]
        fl = []
        for x in gp["rows"]:
            if x["p"]["id"] in HILITE:
                gid = HILITE[x["p"]["id"]][0]
                f = (GAP[gid]["result"], gid) if gid else ("changed", x["p"]["id"])
                if f not in fl:
                    fl.append(f)
        gp["flags"] = sorted(fl, key=lambda f: TGT_SEV.index(f[0]))
        gp["fact"] = tgt_fact(gp["rep"]["id"])[lang]
        gp["ids"] = [x["p"]["id"] for x in gp["rows"]]
    for gp in groups:       # the same company under another market: named on the row, so a repeat is never silent
        gp["also"] = [g2["m"] for g2 in groups if g2 is not gp and g2["m"] != gp["m"] and tgt_first(g2["name"]) == tgt_first(gp["name"])]
    order = [r["market_id"] for r in REG]
    groups.sort(key=lambda gp: (order.index(gp["m"]), TGT_SEV.index(gp["flags"][0][0]) if gp["flags"] else 9,
                                TGT_ST_ORDER.index(gp["rep"]["status"])))
    return allrows, groups


def tgt_flag_glyph(c, kind, cx, cy):
    col = TGT_FLAG[kind][0]
    if kind == "CONTRADICTED":                  # red x: contradicted, never colour alone
        c.add("<path d='M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f' stroke='%s' stroke-width='2.4' stroke-linecap='round'/>"
              % (cx - 5, cy - 5, cx + 5, cy + 5, cx - 5, cy + 5, cx + 5, cy - 5, col))
    elif kind == "UNCONFIRMED":                 # slate dashed ring: not confirmed
        c.add("<circle cx='%.1f' cy='%.1f' r='6' fill='none' stroke='%s' stroke-width='1.8' stroke-dasharray='3 2'/>" % (cx, cy, col))
    else:
        c.add(glyph("tri_down", cx, cy, col, 5))


def tgt_flag_text(f, lang):
    if f[0] == "changed":       # say what it changed to: the outcome recorded on that row
        return "%s · %s %s · %s" % (TGT_FLAG[f[0]][1][lang != "en"], T_("outcome now:", "исход теперь:", lang),
                                     OUT_LABEL[PLY[f[1]]["outcome"]][lang != "en"], f[1])
    return "%s · %s" % (TGT_FLAG[f[0]][1][lang != "en"], f[1])


def fig_targets(lang, part):
    T = tt(lang)
    ctx = Ctx()
    allrows, groups = target_groups(ctx, lang)
    parts = target_split()
    N = len(parts)
    mine = [(m, [gp for gp in groups if gp["m"] == m]) for m in parts[part - 1]]
    own = [x for _, gs in mine for gp in gs for x in gp["rows"]]
    mg = [gp for _, gs in mine for gp in gs]
    flagged = [gp for gp in mg if gp["flags"]]
    fc = Counter(gp["flags"][0][0] for gp in flagged)
    fw = {"CONTRADICTED": ("contradicted", "опровергнуто:"), "UNCONFIRMED": ("unconfirmed", "не подтверждено:"),
          "changed": ("changed state", "смена состояния:")}
    what = ", ".join(("%d %s" % (fc[k], fw[k][0])) if lang == "en" else TGT_COUNT_FMT % (fw[k][1], fc[k]) for k in TGT_SEV if fc[k])
    # round 8: the headline counts distinct companies; a company listed under two markets fills two rows, named here
    firsts = Counter(tgt_first(gp["name"]) for gp in mg)
    twice = [next(gp["name"].split(" (")[0] for gp in mg if tgt_first(gp["name"]) == k) for k in firsts if firsts[k] > 1]
    ncomp = len(firsts)
    rows_w = (T("%d companies" if ncomp != 1 else "%d company", "компаний: %d") % ncomp if ncomp == len(mg) else
              T("%d companies in %d rows (%s %s)", "компаний: %d, строк: %d (у %s %s)") % (
                  ncomp, len(mg), T(" and ", " и ").join(twice),
                  T("each fill two" if len(twice) > 1 else "fills two", "по две строки")
                  if max(firsts.values()) == 2 else T("fill several", "по нескольку строк")))
    take = (T("%s; %d rows carry a flag (%s); the rest are shown as last registered.",
              "%s; отмечено строк: %d (%s); остальные \u2013 по последней строке реестра.") % (rows_w, len(flagged), what)
            if flagged else T("%s; no row carries a flag; each is shown as last registered.",
                              "%s; отмеченных строк нет; каждая \u2013 по последней строке реестра.") % rows_w)
    take = take[0].upper() + take[1:]   # RU starts "компаний: N"
    narrow = W < 600
    X0, XR = 36, W - 36
    if narrow:
        FW = XR - X0
    else:
        NW, SW = 290, 250
        XS_, XF = X0 + NW + 16, X0 + NW + 16 + SW + 16
        FW = XR - XF
    stl = lambda gp: sword(gp["rep"]["status"], lang)
    idl = lambda gp: ", ".join(gp["ids"])
    also = lambda gp: T("also under: %s", "также в разделе: %s") % "; ".join(rname(m, lang) for m in gp["also"])

    def row(c, y, gp):
        """Draws one company row at y (top); returns its height."""
        yy = y + 22
        if narrow:
            for ln in wrap(gp["name"], FS_BODY, FW, True):
                put(c, X0, yy, ln, FS_BODY, INK, "start", 700, box=FW)
                yy += 22
            shp, col = stat_style(gp["rep"]["status"])
            c.add(glyph(shp, X0 + 6, yy - 5, col, 5))
            st = stl(gp)
            put(c, X0 + 18, yy, st, FS_MIN, col, "start", 700, box=FW - 18)
            idx = X0 + 18 + text_width(st, FS_MIN, True) + 12
            if idx + text_width(idl(gp), FS_MIN) <= XR:
                put(c, idx, yy, idl(gp), FS_MIN, MUTED, box=XR - idx)
            else:
                yy += 20
                put(c, X0 + 18, yy, idl(gp), FS_MIN, MUTED, box=FW - 18)
            yy += 21
            if gp["also"]:
                for ln in wrap(also(gp), FS_MIN, FW - 18):
                    put(c, X0 + 18, yy, ln, FS_MIN, TEAL, box=FW - 18)
                    yy += 20
                yy += 1
            for f in gp["flags"]:
                tgt_flag_glyph(c, f[0], X0 + 6, yy - 5)
                for ln in wrap(tgt_flag_text(f, lang), FS_MIN, FW - 18, True):
                    put(c, X0 + 18, yy, ln, FS_MIN, TGT_FLAG[f[0]][0], "start", 700, box=FW - 18)
                    yy += 20
                yy += 1
            for ln in wrap(gp["fact"], FS_MIN, FW):
                put(c, X0, yy, ln, FS_MIN, INK, box=FW)
                yy += 20
            return yy - 20 - y + 18
        for ln in wrap(gp["name"], FS_BODY, NW, True):
            put(c, X0, yy, ln, FS_BODY, INK, "start", 700, box=NW)
            yy += 22
        for ln in wrap(idl(gp), FS_MIN, NW):
            put(c, X0, yy - 2, ln, FS_MIN, MUTED, box=NW)
            yy += 20
        if gp["also"]:
            for ln in wrap(also(gp), FS_MIN, NW):
                put(c, X0, yy - 2, ln, FS_MIN, TEAL, box=NW)
                yy += 20
        h1 = yy - 20 - y
        yy = y + 21
        shp, col = stat_style(gp["rep"]["status"])
        c.add(glyph(shp, XS_ + 6, yy - 5, col, 5))
        put(c, XS_ + 18, yy, stl(gp), FS_MIN, col, "start", 700, box=SW - 18)
        for f in gp["flags"]:
            yy += 21
            tgt_flag_glyph(c, f[0], XS_ + 6, yy - 5)
            fls = wrap(tgt_flag_text(f, lang), FS_MIN, SW - 18, True)
            for j, ln in enumerate(fls):
                put(c, XS_ + 18, yy + 20 * j, ln, FS_MIN, TGT_FLAG[f[0]][0], "start", 700, box=SW - 18)
            yy += 20 * (len(fls) - 1)
        h2 = yy - y
        yy = y + 21
        for ln in wrap(gp["fact"], FS_MIN, FW):
            put(c, XF, yy, ln, FS_MIN, INK, box=FW)
            yy += 20
        return max(h1, h2, yy - 20 - y) + 16

    def draw(c, y):
        if not narrow:
            put(c, X0, y + 22, T("company · register rows", "компания · строки реестра"), FS_MIN, MUTED, box=NW)
            put(c, XS_, y + 22, T("status · flag", "статус · отметка"), FS_MIN, MUTED, box=SW)
            put(c, XF, y + 22, T("latest registered fact", "последний факт в реестре"), FS_MIN, MUTED, box=FW)
            y += 26
        for m, gs in mine:
            y = lines_put(c, 24, y + 30, "%s · %s" % (rname(m, lang), T("%d company" if len(gs) == 1 else "%d companies", "компаний: %d") % len(gs)),
                          W - 48, FS_KICKER, TEAL, 800, 22) - 14
            for k, gp in enumerate(gs):
                h = row(Canvas(W, 10, "p", "p"), y, gp)
                if gp["flags"]:
                    fcol = TGT_FLAG[gp["flags"][0][0]][0]
                    rect(c, 20, y + 2, W - 40, h - 4, fcol, 0.08, rx=6)
                    rect(c, 20, y + 2, 4, h - 4, fcol, 1, rx=2)
                elif k % 2 == 0:
                    rect(c, 20, y + 2, W - 40, h - 4, INK, 0.035, rx=6)
                row(c, y, gp)
                y += h
        return y + 8
    sub_ctx = ctx_sub(ctx, own)
    cap, status = captions(sub_ctx, lang)
    status = stat_line("Status - row status of each company in MARKET_PLAYERS.csv: ", "Статус - статус строки каждой компании в MARKET_PLAYERS.csv: ",
                       [x["p"]["id"] for x in own], lang,
                       [T("one row per company: the latest row that is not UNKNOWN; flag = state changed, or gap result CONTRADICTED / UNCONFIRMED",
                          "одна строка на компанию: последняя строка, кроме UNKNOWN; отметка = состояние изменилось либо результат пробела CONTRADICTED / UNCONFIRMED")])
    fl = footer_lines(cap, status, lang)
    y0 = 96 + block_h(take, W - 48, FS_BODY, 700, 22)
    ch = draw(Canvas(W, 10, "p", "p"), y0)
    H = ch + foot_h(fl)
    desc = T("Companies named in TARGET_MARKETS, part %d of %d, one row per company (rows of several research rounds merged): ",
             "Компании, названные в TARGET_MARKETS, часть %d из %d, одна строка на компанию (строки разных раундов объединены): ") % (part, N) + "; ".join(
        "%s (%s; %s)%s" % (gp["name"], stl(gp), idl(gp), "".join(" - " + tgt_flag_text(f, lang) for f in gp["flags"])) for gp in mg) + ". " + take
    c = make_canvas(H, T("Target companies: current state (%d of %d)", "Целевые компании: текущее состояние (%d из %d)") % (part, N),
                    T("One row per company in each market, rounds merged; %d rows for %d companies in %d parts",
                      "Одна строка на компанию в каждом рынке, раунды объединены; %d строк, %d компаний, %d части") % (
                        len(groups), len({tgt_first(gp["name"]) for gp in groups}), N),
                    T("TARGET COMPANIES", "ЦЕЛЕВЫЕ КОМПАНИИ"), desc)
    banner(c, 106, take)
    draw(c, y0)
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
OTHER_COL = MUTED            # "other": muted, drawn hollow where the chart supports it
TINT_TEXT = {T1: GREEN, T2: BLOCKED}      # a dark tint fills a swatch or bar; text in that class takes the parent hue
GAP_CLASSES = [("CONTRADICTED", BLOCKED), ("UNCONFIRMED", PLANNED), ("SECONDARY only", VIOLET), ("NOT DISCLOSED", TEAL),
               ("UNKNOWN", PLANNED), ("PARTLY CLOSED", T1), ("CLOSED", GREEN), ("other", OTHER_COL)]
GAP_HOLLOW = {"UNKNOWN", "other"}       # outline only: unknown is not bad
VERDICTS = [("CONFIRMED", GREEN), ("CONFIRMED_WITH_CORRECTION", T1), ("NOT_PRIMARY", VIOLET), ("SOURCE_UNREACHABLE", PLANNED),
            ("SCOPE_MISMATCH", T2), ("QUOTE_NOT_FOUND", BLOCKED)]
VIEW_ID = re.compile(r"R\d+-V\d+")


FIELD_RU = {"scope": "охват", "quote": "цитата", "source_locator": "место в источнике", "metric": "показатель", "period": "период",
            "value_text": "текст значения", "source_date": "дата источника", "notes": "примечания", "unit": "единица", "value": "значение",
            "entity": "субъект", "publisher": "издатель", "basis": "основа", "access": "доступ", "source_type": "тип источника"}


def gap_word(k, lang):
    """A gap result in the figure language: the status words stay, the English qualifiers are translated."""
    if lang == "en":
        return k
    return ru_terms(k.replace(" with caveat", " с оговоркой"))


def gap_class(res):
    if res.startswith("CLOSED"):
        return "CLOSED"
    return res if res in [c for c, _ in GAP_CLASSES if c != "other"] else "other"


VCOL = {"CONFIRMED": GREEN, "CONFIRMED_WITH_CORRECTION": T1, "SOURCE_UNREACHABLE": PLANNED, "NOT_PRIMARY": VIOLET,
        "VALUE_MISMATCH": BLOCKED, "SCOPE_MISMATCH": T2, "QUOTE_NOT_FOUND": BLOCKED}
VORDER = ["CONFIRMED", "CONFIRMED_WITH_CORRECTION", "SOURCE_UNREACHABLE", "NOT_PRIMARY", "VALUE_MISMATCH", "SCOPE_MISMATCH", "QUOTE_NOT_FOUND"]


def vlog_round(note):
    m = re.match(r"\[round (\d+)\]", note)
    return int(m.group(1)) if m else 1


def fig_gaps(lang):
    """Round 2 (2026-12-21): four gap classes per market, verdict totals, row outcomes; tools/market_tables.py."""
    import market_tables as mt
    return mt.desktop(mt.gaps(lang))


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
    # round-2 redesign (2026-12-21): two panels with one message each - where Russian ad money goes (AKAR, one year)
    # and how big online education is (Smart Ranking, one quarter); the other R14 rows stay on the page and in the CSV
    sr_q = [dict(bar_item(ctx, rid, lang, label=cap1(reg_text(rid, "metric", lang)), subj=sub_of(g(rid), lang)), t="hbar")
            for rid in ("R14-010", "R14-012")]
    # round 6: the panels are stacked at full width (longer bars), and on the desktop each unit line prints its own
    # scale, because a year of advertising and a quarter of education are on separate scales (the phone frame adds
    # the same "scale: 0-X" line itself)
    scl = lambda items: ("" if W < 600 else T("; scale 0–%s (this panel only)", "; шкала 0–%s (только эта панель)") % max(items, key=lambda b: b["val"])["txt"])
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit + scl(items), items=items, vmax=vmax_of(items), col=col)
    rows = [[P(1, T("AKAR: advertising volume in 2025", "АКАР: объём рекламы в 2025 году"),
               T("RUB billion; one year; linear scale from 0; the regional figure excludes Moscow", "млрд ₽; один год; линейная шкала от 0; региональная цифра - без Москвы"), akar)],
            [P(1, T("Smart Ranking: online education, Q3 2026", "Smart Ranking: онлайн-образование, III кв. 2026"),
               T("RUB billion; one quarter; linear scale from 0; a rating agency's estimate", "млрд ₽; один квартал; линейная шкала от 0; оценка рейтингового агентства"), sr_q)]]
    r1, r2, r10 = g("R14-001"), g("R14-002"), g("R14-010")
    take = T("Internet services took %s of Russian media advertising in 2025 (D71: %s of %s, AKAR); the top-100 online-education companies earned %s in Q3 2026 (Smart Ranking, %s).",
             "Интернет-сервисы получили %s медийной рекламы России в 2025 году (D71: %s из %s, АКАР); топ-100 компаний онлайн-образования заработали %s в III кв. 2026 (Smart Ranking, %s).") % (
        pct(d71["value"], lang), fmt_row(r2, lang), fmt_row(r1, lang), fmt_row(r10, lang), sword(r10["status"], lang))
    status = stat_line("Status - AKAR company rows are VERIFIED, Smart Ranking is a rating agency; by row status: ",
                       "Статус - строки АКАР - VERIFIED, Smart Ranking - рейтинговое агентство; по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang, [der_note(["D71"], lang)])
    return figure_frame(lang, T("The Russian market: advertising and online education", "Российский рынок: реклама и онлайн-образование"),
                        T("Rows in roubles from AKAR and Smart Ranking; panels by unit", "Строки в рублях: АКАР и Smart Ranking; панели по единицам"),
                        T("RUB, BY UNIT", "РУБЛИ, ПО ЕДИНИЦАМ"), take, INK, rows, ctx, status)


def fig_outcomes(lang):
    """Round 2 (2026-12-21): one ranked table, loss / profit as word + glyph; tools/market_tables.py."""
    import market_tables as mt
    return mt.desktop(mt.outcomes(lang))


GATES = ["R11-003", "R11-004", "R11-012", "R13-013", "R13-014", "R13-015", "R13-003", "R13-012", "R13-005", "R10-017", "R10-018", "R10-019",
         "R10-037", "R10-038", "R10-039", "R10-041", "R15-009", "R15-006", "R15-007", "R14-034", "R14-035", "R14-036", "R14-037",
         "R11-029", "R11-030", "R11-031"]


def fig_gates(lang):
    """Round 2 (2026-12-21): the gates grouped by what they decide (one table); tools/market_tables.py."""
    import market_tables as mt
    return mt.desktop(mt.gates(lang))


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
    banner(c, 106, take)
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
            rect(c, 20, y - 2, W - 40, RH, INK, 0.035, rx=4)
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
    """The first VERIFIED position of the stance in the market, by id (research round, then row number); the first of
    any status when none is VERIFIED."""
    cand = sorted([w for w in VIEW.values() if w["market_id"] == m and w["stance"] == stance],
                  key=lambda w: (w["status"] != "VERIFIED",) + tuple(int(x) for x in re.match(r"R(\d+)-V(\d+)", w["id"]).groups()))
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
            who = wrap(ent_ru(w["who"], lang), FS_SMALL, CW - 28, True)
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
        "%s: %s - %s; %s - %s" % (rname(m, lang), ent_ru(p[0]["w"]["who"], lang), p[0]["w"]["id"], ent_ru(p[1]["w"]["who"], lang), p[1]["w"]["id"]) for m, p, _ in blocks) + ". " + take
    c = make_canvas(H, T("Opposing views: one bull, one bear per market", "Бычья и медвежья позиции по рынкам"),
                    T("Who says it, what the claim is, and the register id", "Кто говорит, в чём утверждение, и id строки"),
                    T("BULL AND BEAR", "БЫЧЬИ И МЕДВЕЖЬИ"), desc)
    banner(c, 106, take)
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


# ---------------------------------------------------------------------------------------------------
# 10. round-3 figures: funding routes, adjacent demand, platform rules, deals, horizon, time series

RED = BLOCKED


def cur_amt(v, code, lang):
    """A plain-currency amount (unit 'USD', 'GBP', 'EUR', 'KZT'): full digits below a million, else M / B."""
    v = float(v)
    sign = {"USD": "$", "GBP": "£", "EUR": "€"}.get(code)
    if v >= 1e6:
        n, en_u, ru_u = (v / 1e9, "B", "млрд") if v >= 1e9 else (v / 1e6, "M", "млн")
        p = 0 if abs(n - round(n)) < 1e-9 else 1 if abs(n * 10 - round(n * 10)) < 1e-6 else 2
        s = fnum(n, lang, p)
        if lang == "en":
            return "%s%s %s" % (sign, s, en_u) if sign else "%s %s %s" % (code, s, en_u)
        return "%s%s%s%s%s" % (s, NB, ru_u, NB, sign or RU_CODE.get(code, code))
    s = fnum(v, lang, 0 if v == int(v) else 2)
    if lang == "en":
        return sign + s if sign else "%s %s" % (code, s)
    return "%s%s%s" % (s, NB, sign or RU_CODE.get(code, code))


RU_CODE = {"KZT": "тенге"}          # a Russian figure writes the tenge as a word, as its unit lines do


def amounts_in(s, lang):
    """Every '$200,000' / '£150,000' / '€0.5 million' inside a register text, re-written in the figure language
    (the digits are the register's own; nothing is converted)."""
    out = []
    for sym, n, sc in re.findall(r"([$£€])(\d[\d,]*(?:\.\d+)?)(?:\s?(million|billion))?", s):
        code = {"$": "USD", "£": "GBP", "€": "EUR"}[sym]
        n = n.replace(",", "")
        out.append(money(n, "%s %s" % (code, sc), lang) if sc else cur_amt(float(n), code, lang))
    return out


def amount(r, lang):
    u = r["unit"].split(" (")[0]
    w = u.split(" ")
    if re.match(r"^[A-Z]{3}$", w[0]) and (len(w) == 1 or w[1] == "over"):      # 'GBP over rolling 3 financial years'
        return cur_amt(r["value"], w[0], lang)
    if u.startswith("percent") or u == "%":
        return pct(r["value"], lang)
    return fmt_row(r, lang)


def status_legend(c, x, y, sts, lang, box=None):
    for st in sts:
        shp, col = stat_style(st)
        c.add(glyph(shp, x + 8, y - 5, col, 6))
        put(c, x + 22, y, sword(st, lang), FS_SMALL, INK, box=300)
        x += 22 + text_width(sword(st, lang), FS_SMALL) + 28
    return x


# --- 10a. funding routes -----------------------------------------------------------------------------
def fig_funding(lang):
    """Round 2 (2026-12-21): success rates on one scale first, then the largest amounts per entity; tools/market_tables.py."""
    import market_tables as mt
    return mt.desktop(mt.funding(lang))


# --- 10b. adjacent demand ----------------------------------------------------------------------------
DEMAND = [
    (("Supplements", "БАД"), [("R24-113", "US", "used any dietary supplement in the past 30 days", "принимали любую БАД за последние 30 дней")]),
    (("Health wearables", "Носимые устройства для здоровья"), [
        ("R24-190", "US", "use a wearable device for health management", "используют носимое устройство для здоровья"),
        ("R31-006", "US", "have a smartwatch", "имеют умные часы")]),
    (("Sleep", "Сон"), [
        ("R24-152", "US", "have used a sleep-tracking device", "пользовались устройством для отслеживания сна"),
        ("R24-162", "US", "trouble staying asleep most days or every day", "трудно не просыпаться ночью \u2013 большинство дней или каждый день"),
        ("R24-161", "US", "trouble falling asleep most days or every day", "трудно заснуть \u2013 большинство дней или каждый день")]),
    (("Meditation", "Медитация"), [("R24-022", "US", "used meditation in the past 12 months", "практиковали медитацию за последние 12 месяцев")]),
    (("Lucid dreaming", "Осознанные сновидения"), [
        ("R24-111", "pooled", "had at least one lucid dream in their life", "хотя бы раз видели осознанный сон"),
        ("R24-112", "pooled", "lucid dream once a month or more", "видят осознанные сны раз в месяц или чаще")]),
    (("Crypto", "Криптовалюта"), [
        ("R24-109", "US", "used cryptocurrency in any way in the prior year", "так или иначе использовали криптовалюту за прошлый год"),
        ("R24-009", "UK", "currently hold cryptoassets", "сейчас владеют криптоактивами")])]


def fig_demand(lang):
    T = tt(lang)
    ctx = Ctx()
    items = []
    for (gen, gru), rs in DEMAND:
        for rid, cc, en, ru in rs:
            r = ctx.g(rid)
            cw = {"US": T("United States", "США"), "UK": T("United Kingdom", "Великобритания"),
                  "pooled": T("several countries, pooled", "несколько стран, сводно")}[cc]
            if r["unit"] != "%":
                raise SystemExit("demand row %s is not a share" % rid)
            items.append(dict(grp=T(gen, gru), r=r, cc=cw, lab=T(en, ru), sub="%s · %s · %s · %s · %s" % (cw, ent_ru(r["entity"], lang), period(r["period"], lang), rid, sword(r["status"], lang))))
    LW, BX0, BX1 = 540, 600, 1060
    for it in items:
        it["l1"] = wrap(cap1(it["lab"]), FS_SMALL, LW, True)
        it["l2"] = wrap(it["sub"], FS_MIN, LW)
        it["h"] = 20 * (len(it["l1"]) + len(it["l2"])) + 14
    lo = min(items, key=lambda i: float(i["r"]["value"]))
    hi = max(items, key=lambda i: float(i["r"]["value"]))
    take = T("Shares who already do, own or report an adjacent thing range from %s (%s, %s) to %s (%s, %s). Each bar is its own survey, country, year and question; the bars share only the 0-100%% axis and add up to no market.",
             "Доли тех, кто уже делает, имеет или отмечает смежное: от %s (%s, %s) до %s (%s, %s). Каждый столбец \u2013 свой опрос, страна, год и вопрос; общая у столбцов только ось 0-100 %%, рынка они не составляют.") % (
        pct(lo["r"]["value"], lang), lo["cc"], lo["r"]["id"], pct(hi["r"]["value"], lang), hi["cc"], hi["r"]["id"])
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    y_ax = y_leg + 34
    groups = []
    for it in items:
        if not groups or groups[-1][0] != it["grp"]:
            groups.append((it["grp"], []))
        groups[-1][1].append(it)
    body = sum(32 + sum(i["h"] for i in its) for _, its in groups)
    note = T("Lucid-dreaming shares are a meta-analytic mean pooled over published studies (many student samples), not a population survey.",
             "Доли осознанных сновидений \u2013 средняя метаанализа по опубликованным исследованиям (много выборок студентов), а не опрос населения.")
    nh = block_h(note, W - 48, FS_MIN)
    ch = y_ax + 26 + body + 14 + nh + 12
    cap, _ = captions(ctx, lang)
    status = stat_line("Status \u2013 by row status: ", "Статус \u2013 по статусу строк: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Shares of adults who already do adjacent things: ", "Доли взрослых, которые уже делают смежное: ") + "; ".join(
        "%s %s (%s, %s)" % (i["lab"], pct(i["r"]["value"], lang), i["r"]["entity"], period(i["r"]["period"], lang)) for i in items) + ". " + take
    c = make_canvas(H, T("Who already does the adjacent thing", "Кто уже делает смежное"),
                    T("Share of respondents, per survey; one 0-100% axis, no common market", "Доля опрошенных по каждому опросу; ось 0-100 %, без общего рынка"),
                    T("ADJACENT DEMAND", "СМЕЖНЫЙ СПРОС"), desc)
    banner(c, 106, take)
    status_legend(c, 24, y_leg, sorted({i["r"]["status"] for i in items}, key=STATUS_WORD.index), lang)
    X = lambda v: BX0 + v / 100.0 * (BX1 - BX0)
    for v in (0, 25, 50, 75, 100):
        put(c, X(v), y_ax + 12, pct(str(v), lang), FS_MIN, MUTED, "middle", box=70)
    ytop = y_ax + 26
    for v in (0, 25, 50, 75, 100):
        line(c, X(v), ytop, X(v), ytop + body, LINE, 1, 0.5 if v else 0.9)
    y = ytop
    for gname, its in groups:
        put(c, 24, y + 22, gname.upper(), FS_KICKER, TEAL, "start", 800, box=LW, spacing=0.5)
        y += 32
        for k, it in enumerate(its):
            yy = y + 18
            for ln in it["l1"]:
                put(c, 24, yy, ln, FS_SMALL, INK, "start", 700, box=LW)
                yy += 20
            for ln in it["l2"]:
                put(c, 24, yy, ln, FS_MIN, MUTED, box=LW)
                yy += 20
            v = float(it["r"]["value"])
            shp, col = stat_style(it["r"]["status"])
            cy = y + it["h"] / 2 - 2
            rect(c, BX0, cy - 10, X(v) - BX0, 20, col, 0.85, "none", 1, 3)
            c.add(glyph(shp, X(v) + 14, cy, col, 6))
            put(c, X(v) + 28, cy + 6, pct(it["r"]["value"], lang), FS_SMALL, col, "start", 800, box=W - 24 - X(v) - 28)
            y += it["h"]
    lines_put(c, 24, y + 22, note, W - 48, FS_MIN, MUTED)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# --- 10c. platform rules matrix ----------------------------------------------------------------------
PCATS = [("supp", "Supplements", "БАД"), ("dev", "Health / wellness devices", "Устройства для здоровья и велнеса"),
         ("crypto", "Crypto / NFT", "Крипто / NFT"), ("eso", "Esoteric / astrology", "Эзотерика / астрология"),
         ("income", "Income claims", "Обещания дохода")]
PVERD = {"A": ("allowed", "разрешено", GREEN, "circle", False), "C": ("with conditions", "с условиями", AMBER, "diamond", False),
         "B": ("barred", "запрещено", RED, "tri_down", False), "N": ("no rule found", "правила нет", MUTED, "circle", True)}
# our reading of the quoted rule in each cited row (an inference, stated on the figure); the rows carry the wording
PLATFORM_RULES = [
    ("Google Ads", r"Google Ads", {
        "supp": ("C", ["R25-006", "R31-103"], "no disease or cure claims", "без заявлений о лечении"),
        "crypto": ("C", ["R25-010", "R25-012"], "education allowed; exchanges need a licence", "обучение - да; биржам нужна лицензия"),
        "income": ("B", ["R25-004"], "get-rich-quick promises", "обещания быстрого обогащения")}),
    ("Meta", r"\bMeta\b", {
        "supp": ("C", ["R25-096", "R31-036"], "18+, limited claims", "18+, ограниченные заявления"),
        "dev": ("C", ["R25-098", "R31-037"], "no results from the device alone", "без результата только от устройства"),
        "crypto": ("C", ["R25-092", "R31-039"], "trading needs written permission", "торговле нужно разрешение")}),
    ("YouTube (content)", r"YouTube", {
        "supp": ("C", ["R25-129"], "no treatment misinformation", "без ложных сведений о лечении"),
        "eso": ("N", ["R31-105"], "no explicit rule on the page", "явного правила на странице нет")}),
    ("TikTok Ads", r"TikTok", {
        "supp": ("C", ["R25-069", "R25-104"], "18+; KZ needs Ministry approval", "18+; в КЗ - одобрение Минздрава"),
        "dev": ("C", ["R25-102", "R31-031"], "per local law, 18+", "по местному закону, 18+"),
        "crypto": ("C", ["R25-109", "R31-035"], "US/CA may be allowed; no ICOs", "США/Канада - возможно; без ICO"),
        "income": ("B", ["R25-113"], "get-rich-quick offers", "предложения быстрого обогащения")}),
    ("Telegram Ads", r"Telegram", {
        "supp": ("B", ["R25-037", "R31-112"], "supplements listed", "БАД в списке запретов"),
        "dev": ("C", ["R25-038", "R31-113"], "licensed devices only", "только лицензированные"),
        "crypto": ("N", ["R31-117"], "no crypto or NFT rule on the page", "правила о крипто и NFT нет"),
        "eso": ("N", ["R31-116"], "esoteric not named; religious practices barred", "эзотерика не названа; религиозные практики запрещены"),
        "income": ("B", ["R25-039", "R31-115"], "get-rich-quick, MLM", "быстрое обогащение, MLM")}),
    ("Yandex Direct", r"Yandex", {
        "supp": ("C", ["R25-041", "R31-107"], "registration; no treatment claim", "регистрация; без лечебных заявлений"),
        "dev": ("C", ["R25-044", "R31-108"], "registered; no guarantees", "регистрация; без гарантий"),
        "crypto": ("C", ["R25-155", "R25-154"], "where local law permits; barred in RU and UZ lists", "где позволяет закон; запрет в списках РФ и Узбекистана"),
        "eso": ("C", ["R31-111", "R25-153"], "with limits; barred in BY list", "с ограничениями; запрет в списке РБ"),
        "income": ("C", ["R31-110", "R25-151"], "no guaranteed income", "без гарантии дохода")}),
    ("VK Ads", r"\bVK\b", {
        "supp": ("C", ["R25-049", "R31-125"], "legal disclaimer", "обязательное предупреждение"),
        "dev": ("C", ["R25-053", "R25-051"], "disclaimer; no healing promises", "предупреждение; без обещаний исцеления"),
        "crypto": ("B", ["R25-056", "R31-126"], "sales for crypto, NFT named", "продажи за крипто, NFT названы"),
        "eso": ("B", ["R25-054", "R31-124"], "esoterics, tarot, predictions", "эзотерика, таро, предсказания"),
        "income": ("B", ["R25-055"], "fast-earning services", "сервисы быстрого заработка")}),
    ("Stripe", r"Stripe", {
        "supp": ("C", ["R25-015", "R31-118"], "barred only if unsafe or harmful claims", "запрет только при вредных заявлениях"),
        "dev": ("C", ["R25-023", "R31-120"], "regulated devices need approval", "регулируемым нужно одобрение"),
        "crypto": ("C", ["R25-017", "R25-016"], "case by case; ICOs barred", "индивидуально; ICO запрещены"),
        "eso": ("C", ["R31-123"], "barred only in the {c} lists", "запрет только в списках: {c}"),
        "income": ("B", ["R25-020", "R31-122"], "get-rich-quick schemes", "схемы быстрого обогащения")}),
    ("PayPal", r"PayPal", {
        "dev": ("C", ["R31-011"], "medical devices need approval", "мед. изделиям нужно одобрение"),
        "crypto": ("C", ["R31-010"], "pre-approval", "предварительное одобрение"),
        "income": ("B", ["R31-013"], "get-rich-quick, some MLM", "быстрое обогащение, часть MLM")}),
    ("Etsy", r"Etsy", {
        "dev": ("B", ["R31-022"], "medical devices and claims", "мед. изделия и заявления"),
        "crypto": ("B", ["R31-023"], "mining rigs, securities barred; NFT not named", "майнинг-фермы, ценные бумаги - запрет; NFT не названы")}),
    ("Amazon (US)", r"Amazon", {
        "supp": ("C", ["R25-114", "R25-116"], "cGMP, FDA registration, testing", "cGMP, регистрация FDA, тесты"),
        "dev": ("C", ["R25-115"], "FDA clearance by class", "допуск FDA по классу")}),
    ("Indiegogo", r"Indiegogo", {
        "supp": ("B", ["R31-024"], "supplements and cure claims", "БАД и заявления о лечении"),
        "dev": ("C", ["R31-025"], "class III barred", "класс III запрещён"),
        "crypto": ("C", ["R31-026"], "security-like tokens barred", "токены как ценные бумаги - запрет")}),
    ("Kickstarter", r"Kickstarter", {
        "income": ("B", ["R25-071"], "no investment returns offered", "без обещания доходности")}),
]


def fig_platforms(lang):
    T = tt(lang)
    ctx = Ctx()
    for name, rx, cells in PLATFORM_RULES:
        for k, (v, ids, en, ru) in cells.items():
            if v not in PVERD or k not in [x[0] for x in PCATS]:
                raise SystemExit("platform matrix: bad cell %s/%s" % (name, k))
            for i in ids:
                r = ctx.g(i)
                if not re.search(rx, r["entity"] + " " + r["metric"]):
                    raise SystemExit("platform matrix: row %s is not about %s" % (i, name))
    NW = 176
    CW = (W - 48 - NW) / len(PCATS)
    rows = []
    for name, rx, cells in PLATFORM_RULES:
        cl = {}
        for k, (v, ids, en, ru) in cells.items():
            if "{c}" in en:                     # the countries are read from the row, not typed here
                cs = re.search(r"lists for (.+?) \(", ctx.g(ids[0])["value_text"]).group(1)
                cs_ru = cs
                for a, b in (("Japan", "Япония"), ("Mexico", "Мексика"), ("Thailand", "Таиланд"), (" and ", ", ")):
                    cs_ru = cs_ru.replace(a, b)
                en, ru = en.replace("{c}", cs), ru.replace("{c}", cs_ru)
            q = wrap(T(en, ru), FS_MIN, CW - 22)
            sts = sorted({ctx.g(i)["status"] for i in ids} - {"VERIFIED"})
            idl = wrap(", ".join(ids) + ("".join(" · " + sword(s, lang) for s in sts)), FS_MIN, CW - 22)
            cl[k] = (v, q, idl)
        h = max([30 + 19 * (len(q) + len(idl)) + 10 for v, q, idl in cl.values()] + [44])
        rows.append((name, cl, h))
    cnt = Counter(v for _, cl, _ in rows for v, _, _ in cl.values())
    n_cells = len(rows) * len(PCATS)
    b_inc = sum(1 for _, cl, _ in rows if cl.get("income", ("",))[0] == "B")
    take = T("Of %d platform-category cells with a register row, %d allow the category with conditions (for example an age limit, a licence, registration or approval, no cure or income promises), "
             "%d bar it (%d of them for income claims), %d found no rule and %d allow it without conditions; %d of %d cells have no row and are left empty.",
             "Из %d ячеек «площадка-категория» со строкой реестра %d допускают категорию с условиями (например, возраст, лицензия, регистрация или одобрение, без обещаний лечения или дохода), "
             "%d запрещают (%d из них - обещания дохода), в %d правила не найдено, без условий разрешают %d; %d из %d ячеек без строки оставлены пустыми.") % (
        sum(cnt.values()), cnt["C"], cnt["B"], b_inc, cnt["N"], cnt["A"], n_cells - sum(cnt.values()), n_cells)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    y_hd = y_leg + 30
    hd_l = [wrap(T(en, ru), FS_SMALL, CW - 16, True) for _, en, ru in PCATS]
    y0 = y_hd + 20 * max(len(x) for x in hd_l) + 8
    note = T("Each cell is our reading of the rule quoted in the cited rows (an inference, not the platform's wording). Rules are regional and change: read the row before acting.",
             "Каждая ячейка - наше прочтение правила, процитированного в указанных строках (вывод, а не формулировка площадки). Правила зависят от региона и меняются: перед действием прочтите строку.")
    nh = block_h(note, W - 48, FS_MIN)
    ch = y0 + sum(h for _, _, h in rows) + 14 + nh + 10
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - cited rows by status: ", "Статус - указанные строки по статусу: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Platform rules by category: ", "Правила площадок по категориям: ") + "; ".join(
        "%s - %s: %s (%s)" % (name, T(en, ru), T(PVERD[cl[k][0]][0], PVERD[cl[k][0]][1]), ", ".join(dict(PLATFORM_RULES_IDX)[name][k][1]))
        for name, cl, _ in rows for k, en, ru in PCATS if k in cl) + ". " + take
    c = make_canvas(H, T("Platform rules for what the group would sell", "Правила площадок для товаров группы"),
                    T("Ad, payment and marketplace rules; each cell cites its rows", "Реклама, платежи, маркетплейсы; у ячейки - её строки"),
                    T("PLATFORM RULES", "ПРАВИЛА ПЛОЩАДОК"), desc)
    banner(c, 106, take)
    x = 24
    for v in ("A", "C", "B", "N"):
        en, ru, col, shp, hol = PVERD[v]
        c.add(glyph(shp, x + 8, y_leg - 5, col, 6, hol))
        put(c, x + 22, y_leg, T(en, ru), FS_SMALL, INK, box=300)
        x += 22 + text_width(T(en, ru), FS_SMALL) + 30
    put(c, x, y_leg, T("empty = no row in the register", "пусто - строки в реестре нет"), FS_SMALL, MUTED, box=W - 24 - x)
    put(c, 24, y_hd + 15, T("platform", "площадка"), FS_SMALL, MUTED, box=NW)
    for k, ls in enumerate(hd_l):
        for j, ln in enumerate(ls):
            put(c, 24 + NW + k * CW + 8, y_hd + 15 + 20 * j, ln, FS_SMALL, TEAL, "start", 700, box=CW - 16)
    y = y0
    for n, (name, cl, h) in enumerate(rows):
        line(c, 24, y, W - 24, y, LINE, 1, 0.8)
        put(c, 24, y + 24, T(name, name.replace("(US)", "(США)").replace("(content)", "(контент)")), FS_SMALL, INK, "start", 700, box=NW - 8)
        for k, (key, _, _) in enumerate(PCATS):
            if key not in cl:
                continue
            v, q, idl = cl[key]
            en, ru, col, shp, hol = PVERD[v]
            x0 = 24 + NW + k * CW
            rect(c, x0 + 3, y + 4, CW - 6, h - 8, col, 0.10, col, 1, 6)
            c.add(glyph(shp, x0 + 16, y + 19, col, 6, hol))
            put(c, x0 + 30, y + 24, T(en, ru), FS_SMALL, col, "start", 800, box=CW - 40)
            yy = y + 24 + 19
            for ln in q:
                put(c, x0 + 11, yy, ln, FS_MIN, INK, box=CW - 22)
                yy += 19
            for ln in idl:
                put(c, x0 + 11, yy, ln, FS_MIN, MUTED, box=CW - 22)
                yy += 19
        y += h
    line(c, 24, y, W - 24, y, LINE, 1, 0.8)
    lines_put(c, 24, y + 24, note, W - 48, FS_MIN, MUTED)
    draw_footer(c, ch, fl)
    return c, ctx, cap


PLATFORM_RULES_IDX = [(n, cells) for n, _, cells in PLATFORM_RULES]


# --- 10d. deals and comparables ----------------------------------------------------------------------
# (headline row, optional net-price row, label when the entity does not read buyer / target)
DEALS = [("R27-002", None, None), ("R20-1301", "R20-1302", None), ("R20-1299", "R20-1300", None), ("R20-1307", None, None),
         ("R20-1310", None, None), ("R27-001", None, None), ("R20-1397", None, "TTAM Research Institute → 23andMe"),
         ("R20-1305", None, None), ("R20-1304", None, None), ("R4-045", None, None), ("R4-044", None, None)]
DEALS_OTHER_CUR = ["R20-1403"]
TO_USD_M = {"USD million": 1.0, "USD billion": 1000.0}


def deal_money(m, lang):
    """USD million -> $55 M / $1.95 B (the register's own digits)."""
    if m >= 1000:
        s = ("%.3f" % (m / 1000)).rstrip("0").rstrip(".")
        return money(s, "USD billion", lang)
    return money(rdisp(("%.1f" % m).rstrip("0").rstrip(".")), "USD million", lang)


def deal_metric(rid, r, lang):
    """The deal's metric in the figure language. MARKET_TRANSLATIONS_RU.csv still words R4-044 as the round-1
    'headline, up to' price; the row was corrected to the base consideration, so its Russian is built from the English."""
    if lang == "ru" and rid == "R4-044":
        m = re.match(r"Acquisition base consideration \(excl\. up to (\$[\d.]+[MB]) contingent\)$", r["metric"])
        if not m:
            raise SystemExit("R4-044 metric changed; check its Russian wording")
        return "Базовое вознаграждение за покупку (без условной части до %s)" % ru_norm(m.group(1))
    return cap1(reg_text(rid, "metric", lang))


def fig_deals(lang):
    T = tt(lang)
    ctx = Ctx()
    pts = []
    for rid, net, lab in DEALS:
        r = ctx.g(rid)
        if r["unit"] not in TO_USD_M:
            raise SystemExit("deal %s is not in USD: %s" % (rid, r["unit"]))
        m = float(r["value"]) * TO_USD_M[r["unit"]]
        per = re.sub(r"\s*\(.*?\)|;.*$", "", r["period"]).strip()
        per = per[:1].lower() + per[1:] if re.match(r"(Closed|Completed|Announced)\b", per) else per
        p = dict(id=rid, m=m, st=r["status"], label=lab or r["entity"].replace(" / ", " → ", 1),
                 sub="%s · %s · %s · %s" % (deal_metric(rid, r, lang), period(per, lang), rid, sword(r["status"], lang)))
        if net:
            rn = ctx.g(net)
            p["net"] = float(rn["value"]) * TO_USD_M[rn["unit"]]
            p["net_id"] = net
            p["net_st"] = rn["status"]
        approx_ = "~" if re.search(r"\b(approximately|about)\b", r["value_text"]) else ""
        p["txt"] = approx_ + deal_money(m, lang) + ((T(" (net %s)", " (нетто %s)") % deal_money(p["net"], lang)) if net else "")
        if net:
            p["sub"] += T("; net price %s", "; нетто-цена %s") % net
        pts.append(p)
    pts.sort(key=lambda p: -p["m"])
    eur = [ctx.g(i) for i in DEALS_OTHER_CUR]
    note = T("Not on the USD axis (another currency, not converted): ", "Не на оси в долларах (другая валюта, без пересчёта): ") + "; ".join(
        "%s, %s (%s, %s, %s)" % (ent_ru(r["entity"], lang).replace(" / ", " → ", 1), fmt_row(r, lang), per_short(r["period"], lang), r["id"], sword(r["status"], lang)) for r in eur) + ". " + T(
        "Prices are of different kinds (cash price, consideration, enterprise value 'up to', assets bought in a Chapter 11 sale); the axis compares sizes only.",
        "Цены разного рода (денежная цена, вознаграждение, стоимость компании «до», активы из процедуры Chapter 11); ось сравнивает только размер.")
    LW, PX0, PX1 = 440, 480, 900
    for p in pts:
        p["l1"] = wrap(p["label"], FS_SMALL, LW, True)
        p["l2"] = wrap(p["sub"], FS_MIN, LW)
        p["h"] = 20 * (len(p["l1"]) + len(p["l2"])) + 14
    lo_d = math.log10(min(min(p["m"], p.get("net", p["m"])) for p in pts)) - 0.25
    hi_d = math.log10(max(p["m"] for p in pts)) + 0.15
    X = lambda m: PX0 + (math.log10(m) - lo_d) / (hi_d - lo_d) * (PX1 - PX0)
    take = T("Comparable deals in the register run from %s (%s) to %s (%s), %s orders of magnitude apart on a log axis; %d of %d are VERIFIED from filings or company releases.",
             "Сделки-аналоги в реестре \u2013 от %s (%s) до %s (%s), разница %s порядка на логарифмической оси; %d из %d \u2013 VERIFIED по отчётности или релизам компаний.") % (
        pts[-1]["txt"], pts[-1]["label"], pts[0]["txt"], pts[0]["label"], fnum(math.log10(pts[0]["m"] / pts[-1]["m"]), lang, 1),
        sum(1 for p in pts if p["st"] == "VERIFIED"), len(pts))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    ytop = y_leg + 30
    body = sum(p["h"] for p in pts)
    nh = block_h(note, W - 48, FS_MIN)
    ch = ytop + body + 56 + nh + 12
    cap, _ = captions(ctx, lang)
    status = stat_line("Status \u2013 per deal, the marker shape and the word: ", "Статус \u2013 у каждой сделки форма маркера и слово: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Acquisition prices on a log axis: ", "Цены приобретений на логарифмической оси: ") + "; ".join("%s %s (%s, %s)" % (p["label"], p["txt"], p["id"], p["st"]) for p in pts) + ". " + take + " " + note
    c = make_canvas(H, T("Deals and comparables: what buyers paid", "Сделки и аналоги: сколько заплатили"),
                    T("USD, logarithmic axis: each gridline step is a fixed multiple", "Доллары, лог. ось: шаг сетки \u2013 постоянный множитель"),
                    T("LOG AXIS", "ЛОГ. ШКАЛА"), desc)
    banner(c, 106, take)
    x = status_legend(c, 24, y_leg, [s for s in STATUS_WORD if any(p["st"] == s for p in pts)], lang)
    c.add(glyph("circle", x + 8, y_leg - 5, TEAL, 6, True))
    put(c, x + 22, y_leg, T("net price, where printed", "нетто-цена, где напечатана"), FS_SMALL, INK, box=W - 24 - x - 22)
    ticks = [b * 10 ** k for k in range(0, 6) for b in (1, 2, 5) if lo_d <= math.log10(b * 10 ** k) <= hi_d]
    placed = []
    for t in sorted(ticks, key=lambda t: (not str(t).startswith("1"), t)):      # 1x labels first, then 2x / 5x where room
        line(c, X(t), ytop - 4, X(t), ytop + body, LINE, 1, 0.75 if str(t).startswith("1") else 0.35)
        lab = deal_money(t, lang)
        half = text_width(lab, FS_MIN) / 2 + 8
        if all(abs(X(t) - xp) > half + hp for xp, hp in placed):
            put(c, X(t), ytop + body + 22, lab, FS_MIN, MUTED, "middle", box=120)
            placed.append((X(t), half))
    put(c, PX0, ytop + body + 44, T("logarithmic axis, USD", "логарифмическая ось, долл. США"), FS_MIN, MUTED, box=400)
    y = ytop
    for k, p in enumerate(pts):
        if k % 2 == 0:
            rect(c, 20, y - 2, W - 40, p["h"], INK, 0.035, rx=4)
        yy = y + 20
        for ln in p["l1"]:
            put(c, 30, yy, ln, FS_SMALL, INK, "start", 700, box=LW)
            yy += 20
        for ln in p["l2"]:
            put(c, 30, yy, ln, FS_MIN, MUTED, box=LW)
            yy += 20
        cy = y + p["h"] / 2 - 1
        shp, col = stat_style(p["st"])
        line(c, PX0, cy, X(p["m"]), cy, LINE, 1, 0.5, "2 4")
        if "net" in p:
            c.add(glyph("circle", X(p["net"]), cy, TEAL, 6, True))
        c.add(glyph(shp, X(p["m"]), cy, col, 7))
        put(c, X(p["m"]) + 16, cy + 5, p["txt"], FS_SMALL, col, "start", 700, box=W - 24 - X(p["m"]) - 16)
        y += p["h"]
    lines_put(c, 24, ytop + body + 72, note, W - 48, FS_MIN, MUTED)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# --- 10e. horizon timeline ---------------------------------------------------------------------------
_MON_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
_DATE_RX = re.compile(r"(\d{4})-(\d{2})-(\d{2})|(\d{1,2}) (%s) (\d{4})|(%s) (\d{1,2}), (\d{4})" % ("|".join(_MON_EN), "|".join(_MON_EN)))


def find_dates(s):
    out = []
    for m in _DATE_RX.finditer(s):
        if m.group(1):
            out.append(_dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        elif m.group(4):
            out.append(_dt.date(int(m.group(6)), _MON_EN.index(m.group(5)) + 1, int(m.group(4))))
        else:
            out.append(_dt.date(int(m.group(9)), _MON_EN.index(m.group(7)) + 1, int(m.group(8))))
    return out


def ddate(d, lang):
    return "%d %s %d" % (d.day, MONTHS[lang][d.month - 1], d.year)


# lane, kind (date / proposal / span / cluster), ids, field, n-th date in the field, label
HORIZON = [
    ("EU", "date", ["R26-022"], "value_text", 1, "EU greenwashing blacklist (Directive 2024/825) applies", "Применяется «чёрный список» гринвошинга ЕС (Директива 2024/825)"),
    ("EU", "date", ["R26-009"], "value_text", 0, "Commission report on how MiCA is applied is due", "Срок доклада Комиссии о применении MiCA"),
    ("EU", "date", ["R26-002"], "value_text", 0, "AI Act: rules for high-risk areas (Annex III) apply", "AI Act: правила для зон высокого риска (Прил. III)"),
    ("EU", "date", ["R26-062"], "value_text", 0, "Cyber Resilience Act: main obligations apply", "Cyber Resilience Act: основные обязанности"),
    ("EU", "proposal", ["R26-021"], "period", 0, "European Competitiveness Fund to enter into force (proposal)", "Вступление в силу Европейского фонда конкурентоспособности (предложение)"),
    ("EU", "date", ["R26-004"], "value_text", 0, "AI Act: high-risk systems inside regulated products (Annex I)", "AI Act: системы высокого риска в регулируемых изделиях (Прил. I)"),
    ("EU", "span", ["R31-052"], "period", 0, "Proposed {y} envelope for competitiveness and research (proposal)", "Предложенный бюджет {y} на конкурентоспособность и науку (предложение)"),
    ("UK", "cluster", ["R30-102", "R30-103", "R30-104", "R30-105"], "closes", 0, "Innovate UK competitions open on {open} close", "Закрываются конкурсы Innovate UK, открытые на {open}"),
    ("UK", "date", ["R31-075"], "value_text", 2, "FCA cryptoasset authorisation window closes", "Закрывается окно заявок FCA на авторизацию криптофирм"),
    ("UK", "date", ["R31-075"], "value_text", 0, "UK cryptoasset regime starts", "Начинается британский режим для криптоактивов"),
    ("US", "date", ["R29-046"], "period", 1, "DARPA DSO office-wide call (HR001126S0015) closes", "Закрывается общий конкурс DARPA DSO (HR001126S0015)"),
    ("US", "date", ["R26-019"], "value_text", 1, "SBIR / STTR authorised through", "SBIR / STTR разрешены до"),
    ("KZ", "span", ["R29-031"], "period", 0, "Science Fund commercialisation grants, {y} competition", "Гранты Научного фонда на коммерциализацию, конкурс {y}"),
    ("KZ", "span", ["R22-110"], "period", 0, "Science Committee young-scientist grants, {y}", "Гранты Комитета науки для молодых учёных, {y}"),
]
LANES = [("EU", "European Union", "Европейский союз"), ("UK", "United Kingdom", "Великобритания"), ("US", "United States", "США"), ("KZ", "Kazakhstan", "Казахстан")]


def fig_horizon(lang):
    T = tt(lang)
    ctx = Ctx()
    today = max(_dt.date.fromisoformat(r["retrieved_date"]) for r in FIG.values())
    ev = []
    for lane, kind, ids, field, idx, en, ru in HORIZON:
        rs = [ctx.g(i) for i in ids]
        if any(r["basis"] in ("forecast", "market_size_estimate") for r in rs):
            raise SystemExit("horizon: forecast rows are not drawn (%s)" % ids)
        e = dict(lane=lane, kind=kind, rs=rs, label=T(en, ru), prop="(proposal)" in en, id0=rs[0]["id"], id1=rs[0]["id"])
        if kind == "span":
            ys = [int(y) for y in re.findall(r"\b(20\d\d)\b", rs[0][field])[:2]]
            e["d0"], e["d1"] = _dt.date(ys[0], 1, 1), _dt.date(ys[1], 12, 31)
            e["dtxt"] = "%d\u2013%d" % (ys[0], ys[1])
        elif kind == "cluster":
            ds = []
            for r in rs:
                d_ = find_dates(re.search(r"closes ([^;.]*)", r["value_text"] + " " + r["metric"]).group(1))
                if len(d_) != 1:
                    raise SystemExit("horizon: a closing date is missing in %s" % r["id"])
                ds.append((d_[0], r["id"]))
            (e["d0"], e["id0"]), (e["d1"], e["id1"]) = min(ds), max(ds)
            e["dtxt"] = "%s \u2013 %s" % (ddate(e["d0"], lang), ddate(e["d1"], lang))
            opened = {d for r in rs for d in find_dates(r["period"])}
            if len(opened) != 1:
                raise SystemExit("horizon: the competitions were not read on one date: %s" % ids)
            e["label"] = e["label"].replace("{open}", ddate(opened.pop(), lang))
        else:
            ds = find_dates(rs[0][field])
            e["d0"] = e["d1"] = ds[idx]
            e["dtxt"] = ddate(ds[idx], lang)
        e["label"] = e["label"].replace("{y}", e["dtxt"])
        # a later check in the verification log that the application window has already closed
        e["closed"] = [d for r in rs for v in VLOG.get(r["id"], []) for m in re.finditer(r"window closed on ([^,;.]*)", v["note"]) for d in find_dates(m.group(1))]
        e["past"] = e["d1"] < today
        ev.append(e)
    a0 = _dt.date(min(e["d0"] for e in ev if e["kind"] != "span" or e["d0"].year >= today.year).year, 7, 1)
    a0 = min(a0, _dt.date(today.year, 7, 1))
    a1 = _dt.date(max(e["d1"] for e in ev if e["kind"] != "span").year + 1, 1, 1)
    LW, PX0, PX1 = 430, 470, 1150
    X = lambda d: PX0 + (min(max(d, a0), a1) - a0).days / float((a1 - a0).days) * (PX1 - PX0)
    for e in ev:
        st = sorted({r["status"] for r in e["rs"]})
        kind_w = {"proposal": T("proposal, not adopted", "предложение, не принято"), "span": T("years only, no day printed", "только годы, дата не напечатана"),
                  "cluster": T("%d competitions", "конкурсов: %d") % len(e["rs"])}.get(e["kind"], "")
        if e["past"]:
            kind_w = T("already applies", "уже применяется")
        if e["closed"]:
            kind_w = (kind_w + "; " if kind_w else "") + T("application window closed %s (verification log)", "приём заявок закрыт %s (журнал проверки)") % ddate(max(e["closed"]), lang)
        e["sub"] = " · ".join([idspan([r["id"] for r in e["rs"]])] + [sword(s, lang) for s in st] + ([kind_w] if kind_w else []))
        e["l1"] = wrap(e["label"], FS_SMALL, LW, True)
        e["l2"] = wrap(e["sub"], FS_MIN, LW)
        e["h"] = 20 * (len(e["l1"]) + len(e["l2"])) + 14
    ahead = [e for e in ev if not e["past"] and e["kind"] in ("date", "cluster")]
    first, last = min(ahead, key=lambda e: e["d0"]), max(ahead, key=lambda e: e["d1"])
    take = T("%d dated rule and programme events lie ahead in the registers, from %s (%s) to %s (%s). Forecasts are left out; proposals and year-only periods are marked.",
             "Впереди в реестрах %d датированных событий правил и программ: от %s (%s) до %s (%s). Прогнозы не показаны; предложения и периоды без точной даты помечены.") % (
        len(ahead), ddate(first["d0"], lang), first["id0"], ddate(last["d1"], lang), last["id1"])
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    y_ax = y_leg + 36
    body = sum(34 + sum(e["h"] for e in ev if e["lane"] == ln) for ln, _, _ in LANES if any(e["lane"] == ln for e in ev))
    ytop = y_ax + 12
    ch = ytop + body + 40
    cap, _ = captions(ctx, lang)
    status = stat_line("Status \u2013 by row status: ", "Статус \u2013 по статусу строк: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Scheduled events: ", "Запланированные события: ") + "; ".join("%s \u2013 %s (%s)" % (e["label"], e["dtxt"], e["rs"][0]["id"]) for e in ev) + ". " + take
    c = make_canvas(H, T("Horizon: dated rules and programme deadlines", "Горизонт: даты правил и сроки программ"),
                    T("Dates as printed in the registers; no forecasts", "Даты как напечатаны в реестрах; без прогнозов"),
                    T("HORIZON TO %d" % (a1.year - 1), "ГОРИЗОНТ ДО %d" % (a1.year - 1)), desc)
    banner(c, 106, take)
    x = 24
    for shp, col, hol, lab in (("diamond", TEAL, False, T("dated event", "событие с датой")), ("diamond", AMBER, True, T("proposal", "предложение")),
                               ("circle", MUTED, False, T("already applies", "уже применяется"))):     # r5: its own shape, not the proposal's
        c.add(glyph(shp, x + 8, y_leg - 5, col, 6, hol))
        put(c, x + 24, y_leg, lab, FS_SMALL, INK, box=300)
        x += 24 + text_width(lab, FS_SMALL) + 30
    rect(c, x, y_leg - 12, 36, 10, VIOLET, 0.5, VIOLET, 1, 2)
    put(c, x + 44, y_leg, T("period; arrow = runs past the axis", "период; стрелка \u2013 за осью"), FS_SMALL, INK, box=W - 24 - x - 44)
    x += 44 + text_width(T("period; arrow = runs past the axis", "период; стрелка \u2013 за осью"), FS_SMALL) + 30
    line(c, x, y_leg - 18, x, y_leg + 4, TEAL, 1.5, 0.9, "5 4")
    put(c, x + 10, y_leg, T("registers read %s", "реестры прочитаны %s") % ddate(today, lang), FS_SMALL, INK, box=W - 24 - x - 10)
    for yv in range(a0.year + 1, a1.year + 1):
        xx = X(_dt.date(yv, 1, 1))
        line(c, xx, ytop, xx, ytop + body, LINE, 1, 0.6)
        put(c, xx, y_ax, str(yv), FS_MIN, MUTED, "middle", box=60)
        put(c, xx, ytop + body + 22, str(yv), FS_MIN, MUTED, "middle", box=60)
    xt = X(today)
    line(c, xt, ytop, xt, ytop + body, TEAL, 1.5, 0.9, "5 4")
    y = ytop
    for ln, en, ru in LANES:
        es = [e for e in ev if e["lane"] == ln]
        if not es:
            continue
        put(c, 24, y + 24, T(en, ru).upper(), FS_KICKER, TEAL, "start", 800, box=LW, spacing=0.5)
        y += 34
        for k, e in enumerate(es):
            if k % 2 == 0:
                rect(c, 20, y - 2, W - 40, e["h"], INK, 0.035, rx=4)
            yy = y + 20
            for s in e["l1"]:
                put(c, 30, yy, s, FS_SMALL, INK, "start", 700, box=LW)
                yy += 20
            for s in e["l2"]:
                put(c, 30, yy, s, FS_MIN, MUTED, box=LW)
                yy += 20
            cy = y + e["h"] / 2 - 1
            if e["kind"] in ("span", "cluster"):
                x0, x1 = X(e["d0"]), X(e["d1"])
                rect(c, x0, cy - 6, max(x1 - x0, 4), 12, VIOLET, 0.5, VIOLET, 1, 2, "5 3" if e["prop"] else None)
                if e["d0"] < a0:            # the period starts before the axis: an arrow, not a false start
                    c.add("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s'/>" % (x0 - 16, cy, x0 - 3, cy - 8, x0 - 3, cy + 8, VIOLET))
                if e["d1"] > a1:            # and ends after it
                    c.add("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s'/>" % (x1 + 16, cy, x1 + 3, cy - 8, x1 + 3, cy + 8, VIOLET))
                tx, anc = (x1 + 10, "start") if x1 + 10 + text_width(e["dtxt"], FS_MIN, True) < W - 24 else (x0 - 10, "end")
                if e["d1"] > a1:
                    tx, anc = x0 - 10, "end"
            else:
                col, hol = (MUTED, True) if e["past"] else (AMBER, True) if e["kind"] == "proposal" else (TEAL, False)
                c.add(glyph("circle", X(e["d0"]), cy, col, 6, False) if e["past"] else glyph("diamond", X(e["d0"]), cy, col, 7, hol))
                tw_ = text_width(e["dtxt"], FS_MIN, True)
                right_ok = X(e["d0"]) + 14 + tw_ < W - 24 and not (X(e["d0"]) + 14 - 4 <= xt <= X(e["d0"]) + 14 + tw_ + 4)
                tx, anc = (X(e["d0"]) + 14, "start") if right_ok else (X(e["d0"]) - 14, "end")    # r5: a date never crosses the today line
                if anc == "end" and tx - tw_ < PX0 - 10:          # no room on the left: start just past the today line
                    tx, anc = max(X(e["d0"]) + 14, xt + 8), "start"
            put(c, tx, cy + 5, e["dtxt"], FS_MIN, INK, anc, 700, box=(W - 24 - tx) if anc == "start" else tx - PX0 + 10)
            y += e["h"]
    draw_footer(c, ch, fl)
    return c, ctx, cap


# --- 10f. time series, small multiples -----------------------------------------------------------------
# (entity prefix, metric pattern, title EN, title RU, value kind, note EN, note RU)
SERIES = [
    ("NIH / RCDC category: Sleep Research", r"annual support level", "NIH: Sleep Research", "NIH: исследования сна", "usdm", "", ""),
    ("NIH / RCDC category: Neurosciences", r"annual support level", "NIH: Neurosciences", "NIH: нейронауки", "usdm", "", ""),
    ("NIH / RCDC category: Complementary and Integrative", r"annual support level", "NIH: Complementary and Integrative Health", "NIH: комплементарная и интегративная медицина", "usdm", "", ""),
    ("NIH / RCDC category: Microbiome", r"annual support level", "NIH: Microbiome", "NIH: микробиом", "usdm", "", ""),
    ("NIH / RCDC category: Dietary Supplements", r"annual support level", "NIH: Dietary Supplements", "NIH: БАД", "usdm", "", ""),
    ("NIH / RCDC category: Regenerative Medicine", r"annual support level", "NIH: Regenerative Medicine", "NIH: регенеративная медицина", "usdm", "", ""),
    ("NIH, all Institutes and Centers", r"competing\): success rate", "NIH research grants: success rate", "Гранты NIH: доля успеха", "pct", "", ""),
    ("NIH BRAIN Initiative", r"BRAIN Initiative total (allocation|appropriated budget)", "NIH BRAIN Initiative budget", "Бюджет NIH BRAIN Initiative", "usdm",
     "{terms}", "{terms}"),
    ("Apple Inc. / Wearables", r"net sales, Wearables", "Apple: Wearables, Home and Accessories", "Apple: носимые, дом и аксессуары", "usdm", "", ""),
    ("Bureau of National Statistics KZ: e-commerce share", r"Share of e-commerce in total retail", "Kazakhstan: online share of retail", "Казахстан: доля онлайна в рознице", "pct", "", ""),
    ("Institute of Noetic Sciences", r"^total revenue$", "IONS (non-profit): total revenue", "IONS (некоммерческая): общий доход", "usd",
     "IRS Form 990 via ProPublica; tax years end in June", "IRS Form 990 через ProPublica; налоговый год до июня"),
    ("International Association for the Study of Dreams", r"^total revenue$", "IASD (non-profit): total revenue", "IASD (некоммерческая): общий доход", "usd",
     "IRS Form 990 via ProPublica; calendar tax years", "IRS Form 990 через ProPublica; календарный налоговый год"),
]
# a series whose definition changes inside the drawn years: entity prefix -> register row that records the break
SERIES_BREAK = {"Bureau of National Statistics KZ: e-commerce share": "R34-038"}
TERM_RU = {"allocation": "распределение", "appropriated budget": "утверждённый бюджет"}

UNIT_LINE = {"usdm": ("USD, fiscal years; axis from 0", "доллары; фин. годы; ось от 0"),
             "pct": ("per cent; axis from 0", "проценты; ось от 0"), "usd": ("USD, tax years; axis from 0", "доллары; налог. годы; ось от 0")}


def sval(v, kind, lang, tick=False):
    if kind == "pct":
        return pct(rdisp(("%.1f" % v).rstrip("0").rstrip(".")), lang)
    m = v if kind == "usdm" else v / 1e6
    if m >= 1000:
        b = m / 1000
        t = ("%.1f" % b) if b >= 10 else ("%.2f" % b)
        if tick:
            t = t.rstrip("0").rstrip(".")
        return money(t, "USD billion", lang)
    if m >= 1:
        return money(("%.0f" % m) if m >= 100 else ("%.2f" % m).rstrip("0").rstrip("."), "USD million", lang)
    return kfmt(m * 1e6, "$", lang)


def series_rows(ent, rx):
    rs = [r for r in FIG.values() if rround(r["id"]) >= 17 and r["entity"].startswith(ent) and re.search(rx, r["metric"]) and r["value"]]
    by = {}
    for r in sorted(rs, key=lambda r: (rround(r["id"]), r["id"])):
        y = int(re.search(r"(20\d\d)", r["period"]).group(1))
        by.setdefault(y, r)                 # one point per year: the first row read for it
    if len(by) < 3:
        raise SystemExit("series %s has fewer than 3 annual points" % ent)
    return [by[y] for y in sorted(by)]


def fig_series(lang):
    T = tt(lang)
    ctx = Ctx()
    panels = []
    for ent, rx, ten, tru, kind, nen, nru in SERIES:
        rs = series_rows(ent, rx)
        for r in rs:
            ctx.g(r["id"])
        units = {r["unit"] for r in rs}
        if len(units) != 1:
            raise SystemExit("series %s mixes units %s" % (ent, units))
        ys = [int(re.search(r"(20\d\d)", r["period"]).group(1)) for r in rs]
        note = T(nen, nru)
        if note == "{terms}":                   # the metric's own word per year span, as printed
            spans = []
            for r, y in zip(rs, ys):
                term = re.search(rx, r["metric"]).group(1)
                if spans and spans[-1][0] == term:
                    spans[-1][2] = y
                else:
                    spans.append([term, y, y])
            note = ", ".join(T("FY%d-%02d '%s'", "%d-%02d ф. г. - «%s»") % (a, b % 100, T(t, TERM_RU[t])) for t, a, b in spans) + T(", as printed", ", как напечатано")
        brk = None
        if ent in SERIES_BREAK:
            br = ctx.g(SERIES_BREAK[ent])
            brk = int(re.search(r"(20\d\d)", br["period"]).group(1))
            note = T("marketplaces counted from %d (%s); earlier years not comparable", "маркетплейсы учтены с %d г. (%s); ранние годы несопоставимы") % (brk, br["id"])
        if kind == "pct":
            coarse = [y for r, y in zip(rs, ys) if places(r["value_text"]) <= 2 and re.match(r"0\.\d+$", r["value_text"])]
            if coarse:
                note = T("FY%s stored to a whole per cent", "%s ф. г. - до целого процента") % ", ".join(map(str, coarse))
        panels.append(dict(rs=rs, title=T(ten, tru), kind=kind, note=note, brk=brk, ys=ys, vs=[float(r["value"]) for r in rs]))
    # round-2 redesign (2026-12-21): two themed groups; each panel is a sparkline on its own axis from 0, with its
    # first -> last values (and the peak, when it lies between) written as text under it - the same text on desktop
    # and phone, so no label is dropped for width in one language or one size
    NC, GAPX = (3 if W >= 600 else 1), 12          # round 6: one column on a phone (two wrapped titles to 3-5 lines)
    PWD = (W - 48 - GAPX * (NC - 1)) / NC
    inner = PWD - 2 * PAD
    CH = 96 if W >= 600 else 80
    TS = FS_BODY
    nih = [p for p, s in zip(panels, SERIES) if s[0].startswith("NIH / RCDC")]
    rest = [p for p in panels if p not in nih]
    groups = [(T("NIH spending by research field (RCDC categories)", "Расходы NIH по областям исследований (категории RCDC)"), nih),
              (T("Other series: grant odds, a programme budget, sales, retail and two non-profits",
                 "Другие ряды: шансы на грант, бюджет программы, продажи, розница и две некоммерческие организации"), rest)]
    for p in panels:
        n = len(p["vs"])
        imax = max(range(n), key=lambda i: p["vs"][i])
        p["tl"] = wrap(p["title"], TS, inner, True)
        p["ul"] = wrap(T(*UNIT_LINE[p["kind"]]).replace(T("; axis from 0", "; ось от 0"), "") + (("; " + p["note"]) if p["note"] else ""), FS_MIN, inner)
        kb = p["ys"].index(p["brk"]) if p.get("brk") in p["ys"] else 0       # never draw an arrow across a method break
        p["vl"] = wrap(("%s → %s" % (sval(p["vs"][kb], p["kind"], lang), sval(p["vs"][-1], p["kind"], lang))) +
                       ((T(" (%d: %s, old method)", " (%d: %s, старый метод)") % (p["ys"][kb - 1], sval(p["vs"][kb - 1], p["kind"], lang))) if kb else ""),
                       FS_SMALL, inner, True)
        p["pl"] = wrap(T("peak %d: %s", "пик %d: %s") % (p["ys"][imax], sval(p["vs"][imax], p["kind"], lang)), FS_MIN, inner) if imax not in (0, n - 1) else []
    rows = []
    for gt, ps in groups:
        for i in range(0, len(ps), NC):
            rw = ps[i:i + NC]
            h = max(22 * len(p["tl"]) + 19 * len(p["ul"]) + 22 * len(p["vl"]) + 19 * len(p["pl"]) for p in rw) + CH + 80
            rows.append((gt if i == 0 else None, rw, h))
    trend = {}
    for p in nih:
        a, b = p["vs"][0], p["vs"][-1]
        trend.setdefault("up" if b > a * 1.02 else "down" if b < a * 0.98 else "flat", []).append(p)
    nm = lambda p: p["title"].split(": ", 1)[-1]
    parts_ = [T("rose in %d of %d fields", "выросли в %d из %d областей") % (len(trend.get("up", [])), len(nih))]
    if trend.get("flat"):
        parts_.append(T("held flat in %s", "не изменились в области «%s»") % ", ".join(nm(p) for p in trend["flat"]))
    for p in trend.get("down", []):
        parts_.append(T("fell in %s (%s → %s)", "снизились в области «%s» (%s → %s)") % (nm(p), sval(p["vs"][0], p["kind"], lang), sval(p["vs"][-1], p["kind"], lang)))
    y_a, y_b = nih[0]["ys"][0], nih[0]["ys"][-1]
    take = T("NIH spending in the fields closest to ASRP's work, FY%d to FY%d: it %s.", "Расходы NIH в областях, ближайших к работе ASRP, %d-%d ф. г.: %s.") % (
        y_a, y_b, ", ".join(parts_[:-1]) + T(" and ", " и ") + parts_[-1] if len(parts_) > 1 else parts_[0])
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    y0 = y_leg + 20 + (mob_leg_extra([s for s in STATUS_WORD if any(r["status"] == s for p in panels for r in p["rs"])], lang)
                       if W < 600 and "mob_leg_extra" in globals() else 0)
    ch = y0 + 4 + sum(h + 12 + (block_h(gt, W - 48, FS_KICKER, 800, 22) + 18 if gt else 0) for gt, _, h in rows)
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - per point, the marker shape and the word: ", "Статус - у каждой точки форма маркера и слово: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Annual series, one panel each: ", "Годовые ряды, по панели на ряд: ") + "; ".join(
        "%s: %s" % (p["title"], ", ".join("%d %s" % (y, sval(v, p["kind"], lang)) for y, v in zip(p["ys"], p["vs"]))) for p in panels) + ". " + take
    c = make_canvas(H, T("NIH research spending and other multi-year series", "Расходы NIH на науку и другие многолетние ряды"),
                    T("Small multiples: each panel has its own axis from 0 and its own unit", "Малые панели: у каждой своя ось от 0 и своя единица"),
                    T("SMALL MULTIPLES", "МАЛЫЕ ПАНЕЛИ"), desc)
    banner(c, 106, take)
    status_legend(c, 24, y_leg, [s for s in STATUS_WORD if any(r["status"] == s for p in panels for r in p["rs"])], lang)
    y = y0 + 4
    for gt, rw, h in rows:
        if gt:
            y = lines_put(c, 24, y + 24, gt, W - 48, FS_KICKER, TEAL, 800, 22) - 6
        for k, p in enumerate(rw):
            x = 24 + k * (PWD + GAPX)
            c.panel(x, y, PWD, h)
            ty = y + 30
            for s in p["tl"]:
                put(c, x + PAD, ty, s, TS, INK, "start", 700, box=inner)
                ty += 22
            for s in p["ul"]:
                put(c, x + PAD, ty, s, FS_MIN, MUTED, box=inner)
                ty += 19
            gy0 = ty + 10
            gy1 = gy0 + CH
            gx0, gx1 = x + PAD + 8, x + PWD - PAD - 8
            top = max(p["vs"]) * 1.15
            Y = lambda v: gy1 - v / top * (gy1 - gy0)
            line(c, gx0 - 8, gy1, gx1 + 8, gy1, MUTED, 1, 0.9)            # the zero line: every axis starts at 0
            n = len(p["vs"])
            XS = lambda i: gx0 + i * (gx1 - gx0) / (n - 1)
            cut = p["ys"].index(p["brk"]) if p.get("brk") in p["ys"] else 0
            for seg in ([range(0, cut), range(cut, n)] if cut else [range(n)]):
                if len(seg) > 1:
                    c.add("<polyline points='%s' fill='none' stroke='%s' stroke-width='2.4' stroke-linejoin='round'/>" % (
                        " ".join("%.1f,%.1f" % (XS(i), Y(p["vs"][i])) for i in seg), TEAL))
            if cut:                     # the definition changes here: a dashed rule, no line across it
                xb = (XS(cut - 1) + XS(cut)) / 2
                line(c, xb, gy0 - 4, xb, gy1, PLANNED, 1.4, 0.9, "4 4")
                put(c, xb + 4, gy1 - 8, T("method break", "смена метода"), FS_MIN, PLANNED, "start", 700, box=gx1 + 8 - xb - 4)
            for i, (vv, r) in enumerate(zip(p["vs"], p["rs"])):
                shp, col = stat_style(r["status"])
                c.add(glyph(shp, XS(i), Y(vv), col, 4))
            put(c, gx0 - 4, gy1 + 20, str(p["ys"][0]), FS_MIN, MUTED, "start", box=60)
            put(c, gx1 + 4, gy1 + 20, str(p["ys"][-1]), FS_MIN, MUTED, "end", box=60)
            ty = gy1 + 46
            for s in p["vl"]:
                put(c, x + PAD, ty, s, FS_SMALL, INK, "start", 700, box=inner)
                ty += 22
            for s in p["pl"]:
                put(c, x + PAD, ty - 2, s, FS_MIN, MUTED, box=inner)
                ty += 19
        y += h + 12
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 11. round-4 figures: figures for the four pages that argue in prose (direction debates, product segments,
#     valuation reconciliation, claim checks). Counts come from the registers and from the structure of the
#     page (headings, "### For" blocks, bracketed ids); a page that does not have that structure aborts the run.
PAGE_ID = re.compile(r"R\d+-[PGV]?\d+|[CDSA]\d+")
OUTCOME_ORDER = ["profitable", "loss_making", "bankrupt_or_ch11", "wound_down", "acquired", "acquisition_agreed",
                 "restructuring", "write_down", "operating_no_accounts", "unknown"]
if set(OUTCOME_ORDER) != set(md.OUTCOMES):
    raise SystemExit("outcome vocabulary changed in market_data.py: update OUTCOME_ORDER")
PINK = T2                    # wound_down: a tint of blocked (no pink in the family palette)
# one colour per outcome, used by every figure that shows outcomes; unknown is always drawn hollow
OUT_COL = {"profitable": GREEN, "loss_making": T2, "bankrupt_or_ch11": BLOCKED, "wound_down": BLOCKED, "acquired": TEAL,
           "acquisition_agreed": TEAL, "restructuring": VIOLET, "write_down": T2, "operating_no_accounts": PLANNED,
           "unknown": PLANNED}
# drawn as an outline only (colour map 02: hue + fill style + a text label; unknown is never red)
OUT_HOLLOW = {"wound_down", "acquisition_agreed", "write_down", "unknown"}
# five outcome classes for the round-6 outcome figures (segments, coverage): (key, outcomes, colour, shape, hollow, EN, RU);
# each class differs from the others by shape as well as colour, and always carries its word
OUT5 = [("profitable", ("profitable",), GREEN, "circle", False, "profitable", "прибыльна"),
        ("deal", ("acquired", "acquisition_agreed"), TEAL, "diamond", False, "acquired or deal agreed", "куплена или сделка согласована"),
        ("trouble", ("loss_making", "restructuring", "write_down", "bankrupt_or_ch11", "wound_down"), BLOCKED, "tri_down", False,
         "loss-making, restructured or failed", "убыточна, реструктуризация или крах"),
        ("noacc", ("operating_no_accounts",), PLANNED, "square", False, "operating, no accounts", "работает, отчётности нет"),
        ("unknown", ("unknown",), PLANNED, "circle", True, "unknown", "неизвестно")]
OUT5_OF = {o: k[0] for k in OUT5 for o in k[1]}
if set(OUT5_OF) != set(md.OUTCOMES):
    raise SystemExit("outcome vocabulary changed in market_data.py: update OUT5")
# three gap classes for the same figures, keyed by gap_class()
GAP3 = [("closed", ("CLOSED", "PARTLY CLOSED"), GREEN, "square", False, "closed or partly closed", "закрыт или закрыт частично"),
        ("open", ("CONTRADICTED", "UNCONFIRMED", "SECONDARY only", "NOT DISCLOSED", "other"), VIOLET, "triangle", False,
         "checked, still open", "проверен, ещё открыт"),
        ("unknown", ("UNKNOWN",), PLANNED, "square", True, "unknown", "неизвестно")]
GAP3_OF = {g_: k[0] for k in GAP3 for g_ in k[1]}
CHECK_COL ={"contradicted": BLOCKED, "unconfirmed": PLANNED, "consistent": GREEN, "not_comparable": TEAL, "not_checked": PLANNED}
if set(CHECK_COL) != set(md.CHECK_RESULTS):
    raise SystemExit("check_result vocabulary changed in market_data.py: update CHECK_COL")
REGFILE = [(re.compile(r"R\d+-P\d+$"), "MARKET_PLAYERS.csv"), (re.compile(r"R\d+-G\d+$"), "MARKET_GAPS.csv"),
           (re.compile(r"R\d+-V\d+$"), "MARKET_VIEWS.csv"), (re.compile(r"R\d+-\d+$"), "MARKET_SOURCE_CACHE.csv"),
           (re.compile(r"C\d+$"), "MARKET_REPO_CLAIMS.csv"), (re.compile(r"[DS]\d+$"), "MARKET_DERIVED.csv"),
           (re.compile(r"A\d+$"), "MARKET_SCENARIO_ASSUMPTIONS.csv")]


def page_body(name, lang):
    fn = name + (".md" if lang == "en" else ".ru.md")
    p = os.path.join(ROOT, "docs", "market", fn)
    if not os.path.exists(p):
        raise SystemExit("PAGE NOT FOUND: %s" % fn)
    s = open(p, encoding="utf-8").read()
    return s[:s.index("<!-- nav-footer")] if "<!-- nav-footer" in s else s


def page_sections(name, lang, level="##", pat=r"\d+\."):
    """[(number-label, title, body)] of the numbered headings of a page; aborts when there are none."""
    t = page_body(name, lang)
    rx = re.compile(r"^%s (%s) (.+)$" % (level, pat), re.M)
    ms = list(rx.finditer(t))
    if not ms:
        raise SystemExit("PAGE STRUCTURE NOT FOUND: no %r headings in %s (%s)" % (level, name, lang))
    out = []
    for k, m in enumerate(ms):
        end = ms[k + 1].start() if k + 1 < len(ms) else len(t)
        nxt = re.search(r"^## ", t[m.end():end], re.M) if level == "###" else None
        out.append((m.group(1), m.group(2).strip(), t[m.end():end if not nxt else m.end() + nxt.start()]))
    return out


ACC_IDS = {r["id"] for r in md.accounts()}


def cited_ids(ctx, s):
    """Distinct register ids written inside square brackets in `s`; each is read through ctx. An id the
    registers do not hold aborts the run."""
    out = []
    for br in re.findall(r"\[([^\]]*)\]", s):
        for i in PAGE_ID.findall(br):
            tab = table_of(i)
            if i in ACC_IDS:
                if i not in out:
                    out.append(i)
                continue
            if tab is None or i not in tab:
                raise SystemExit("PAGE CITES AN ID THAT IS NOT IN THE REGISTERS: %s" % i)
            if i not in out:
                out.append(i)
    for i in out:
        if i in ACC_IDS:      # a row of MARKET_COMPANY_ACCOUNTS.csv: counted, but not part of the figure-row table
            ctx.acc = getattr(ctx, "acc", set()) | {i}
        else:
            ctx.g(i)
    return out


def cut_name(s, size, box):
    s = re.sub(r"`", "", s).split(" (")[0].strip()
    return shorten(s, size, box)


def source_files(ctx, only=None):
    files = []
    for i in ctx.ids:
        if only and not only(i):
            continue
        for rx, f in REGFILE:
            if rx.match(i):
                if f not in files:
                    files.append(f)
                break
    if getattr(ctx, "acc", None) and not only:
        files.append(md.ACCOUNTS)
    return files


def ctx_dates(ctx):
    d = {PLY[i]["retrieved_date"] for i in ctx.ids if i in PLY} | {FIG[i]["retrieved_date"] for i in ctx.ids if FIG_ID.match(i)} | \
        {VIEW[i]["retrieved_date"] for i in ctx.ids if i in VIEW}
    return sorted(d) or [PUBDATE]


def cap4(ctx, lang, what_en, what_ru, ids_en=None, all_files=False):
    """Source caption of a round-4 figure: what was counted, in which registers, the id ranges named, the dates."""
    files = ", ".join(source_files(ctx, None if all_files else ids_en))
    ids = idspan([i for i in ctx.ids if ids_en is None or ids_en(i)])
    dt = fmt_dates(ctx_dates(ctx), lang)
    return {"en": "Source: %s; registers %s (ids %s); retrieved %s." % (what_en, files, ids, dt),
            "ru": "Источник: %s; реестры %s (id %s); получено %s." % (what_ru, files, ids, dt)}


def status_counts(ctx, lang, only=None):
    by = Counter(table_of(i)[i].get("status", "") for i in ctx.ids if (i in PLY or FIG_ID.match(i) or i in VIEW) and (not only or only(i)))
    by.pop("", None)
    if not by:
        return ("Status - counts of register rows; ids and statuses are in the registers." if lang == "en" else
                "Статус - счёт строк реестров; id и статусы указаны в реестрах.")
    parts = ["%s: %d" % (sword(k, lang), by[k]) for k in STATUS_WORD if k in by]
    return ("Status - rows read by status: " if lang == "en" else "Статус - прочитанные строки по статусу: ") + "; ".join(parts) + "."


def swatch(c, x, y, col, hollow=False, shape="square", r=6):
    """A small legend / strip mark: filled, or hollow for unknown. y is the vertical centre."""
    if shape == "circle":
        c.add(glyph("circle", x, y, col, r - 1, hollow))
    else:
        c.add(glyph("square", x, y, col, r - 1, hollow))


def legend_block(c, x, y, items, width, shape="square", adv=24):
    """items: [(colour, hollow, label)]; wraps over lines, returns the y after the last line."""
    cx = x
    for col, hollow, lab in items:
        w = 20 + text_width(lab, FS_SMALL) + 26
        if cx > x and cx + w > x + width:
            cx = x
            y += adv
        swatch(c, cx + 6, y - 5, col, hollow, shape)
        put(c, cx + 20, y, lab, FS_SMALL, INK, box=width)
        cx += w
    return y + adv


# ---------------------------------------------------------------------------------------------------
# 11a. direction debates: rows cited on each side
def fig_balance(lang):
    T = tt(lang)
    ctx = Ctx()
    en = page_sections("DIRECTION_DEBATES", "en")
    ru = page_sections("DIRECTION_DEBATES", lang) if lang == "ru" else en
    if [s[0] for s in en] != [s[0] for s in ru]:
        raise SystemExit("DIRECTION_DEBATES: EN and RU headings differ")
    rows = []
    for (num, _, body), (_, title, _) in zip(en, ru):
        parts = {}
        for blk in re.split(r"^### ", body, flags=re.M)[1:]:
            parts[blk.split("\n")[0].strip()] = blk
        if not {"For", "Against", "Reading"} <= set(parts):
            raise SystemExit("DIRECTION_DEBATES section %s lacks For / Against / Reading" % num)
        op = "\n".join(l for l in parts["Reading"].split("\n") if re.match(r"- \*\*(The rows cannot decide|Next steps):\*\*", l))
        if not op:
            raise SystemExit("DIRECTION_DEBATES section %s: no 'The rows cannot decide' / 'Next steps' lines" % num)
        f, a, o = (cited_ids(ctx, parts["For"]), cited_ids(ctx, parts["Against"]), cited_ids(ctx, op))
        pl = [i for i in cited_ids(ctx, body) if i in PLY]
        rows.append(dict(num=num.rstrip("."), name=title, f=len(f), a=len(a), o=len(o), pl=len(pl),
                         kn=sum(PLY[i]["outcome"] != "unknown" for i in pl)))
    nf, na = sum(r["f"] for r in rows), sum(r["a"] for r in rows)
    more_f = sum(r["f"] > r["a"] for r in rows)
    more_a = sum(r["a"] > r["f"] for r in rows)
    even = len(rows) - more_f - more_a
    plt, pkn = sum(r["pl"] for r in rows), sum(r["kn"] for r in rows)
    take = T("%d directions: %d register rows cited under For and %d under Against (per direction, summed). For has more rows in %d directions, Against in %d, equal in %d. A count of citations is not a measure of the strength of an argument.",
             "%d направлений: под «За» процитировано %d строк реестров, под «Против» \u2013 %d (по направлениям, суммой). Больше строк у «За» в %d направлениях, у «Против» \u2013 в %d, поровну \u2013 в %d. Число ссылок не мера силы довода.") % (
        len(rows), nf, na, more_f, more_a, even)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    RH, CX, SC = 46, 614, None
    mx = max(max(r["f"], r["a"], r["o"]) for r in rows)
    SC = 170.0 / mx
    y_leg = 96 + th + 16
    y_col = y_leg + 34
    y0 = y_col + 26
    ch = y0 + len(rows) * RH + 12
    cap = cap4(ctx, lang, "register ids cited on DIRECTION_DEBATES.md under For, Against and in the rows-cannot-decide and next-steps lines of Reading, counted once per direction and side",
               "id строк реестров, процитированные в DIRECTION_DEBATES.md в блоках «За», «Против» и в строках «Что строки решить не позволяют» и «Следующие шаги» раздела «Разбор», по одному разу на направление и сторону",
               lambda i: i in PLY, True)
    cap = {k: v.replace("(ids ", "(player rows ").replace("(id ", "(строки игроков ") for k, v in cap.items()}
    fl = footer_lines(cap, status_counts(ctx, lang), lang)
    H = ch + foot_h(fl)
    desc = T("Per direction, register rows cited under For, under Against and as open items. ", "По направлениям: строки реестров под «За», под «Против» и среди открытых вопросов. ") + "; ".join(
        "%s: %d / %d / %d" % (r["name"], r["f"], r["a"], r["o"]) for r in rows) + ". " + take
    c = make_canvas(H, T("Direction debates: register rows cited per side", "Дебаты: строки реестров по сторонам"),
                    T("Distinct ids cited per direction on the debates page (rows)", "Разные id, процитированные по направлениям (строк)"),
                    T("DEBATES", "ДЕБАТЫ"), desc)
    banner(c, 106, take)
    legend = [("bull", T("For: rows cited", "За: процитировано строк"), GREEN, "triangle"),
              ("bear", T("Against: rows cited", "Против: процитировано строк"), AMBER, "tri_down"),
              ("mixed", T("Open: rows named in cannot-decide and next steps", "Открыто: строки в «не позволяют решить» и «шагах»"), BLUE, "diamond")]
    x = 24
    for k, lab, col, sh in legend:
        rect(c, x + 2, y_leg - 11, 12, 12, col, 0.9, rx=2)      # r5: a square chip, the same mark as the bars it keys
        put(c, x + 24, y_leg, lab, FS_SMALL, INK, box=W - 48 - x)
        x += 24 + text_width(lab, FS_SMALL) + 32
    put(c, 24, y_col + 12, T("direction", "направление"), FS_MIN, MUTED, box=250)
    put(c, CX, y_col + 12, T("◄ For | Against ►", "◄ За | Против ►"), FS_MIN, MUTED, "middle", box=240)
    put(c, 836, y_col + 12, T("open", "открыто"), FS_MIN, MUTED, box=90)
    put(c, 960, y_col + 12, T("player rows", "строк игроков"), FS_MIN, MUTED, "middle", box=140)
    put(c, 1108, y_col + 12, T("outcome known", "исход известен"), FS_MIN, MUTED, "middle", box=136)
    y = y0
    for k, r in enumerate(rows):
        if k % 2 == 0:
            rect(c, 20, y - 3, W - 40, RH, INK, 0.035, rx=4)
        nm = wrap("%s. %s" % (r["num"], r["name"]), FS_MIN, 372)
        if len(nm) > 2:
            raise SystemExit("direction name needs more than two lines: %r" % r["name"])
        cy = y + RH / 2 - 3
        ty = cy + 5 - 9.5 * (len(nm) - 1)          # r5: the name block is centred on the bar, not above it
        for ln in nm:
            put(c, 24, ty, ln, FS_MIN, INK, box=372)
            ty += 19
        wf, wa, wo = r["f"] * SC, r["a"] * SC, r["o"] * SC
        rect(c, CX - wf, cy - 9, wf, 18, GREEN, 0.9, rx=2)
        rect(c, CX, cy - 9, wa, 18, AMBER, 0.9, rx=2)
        put(c, CX - wf - 6, cy + 6, str(r["f"]), FS_SMALL, INK, "end", 700, box=60)
        put(c, CX + wa + 6, cy + 6, str(r["a"]), FS_SMALL, INK, "start", 700, box=60)
        rect(c, 836, cy - 9, wo, 18, BLUE, 0.9, rx=2)
        put(c, 836 + wo + 6, cy + 6, str(r["o"]), FS_SMALL, INK, "start", 700, box=60)
        put(c, 960, cy + 6, str(r["pl"]) if r["pl"] else "0", FS_SMALL, INK if r["pl"] else MUTED, "middle", 700, box=60)
        put(c, 1108, cy + 6, str(r["kn"]) if r["pl"] else "-", FS_SMALL, INK if r["pl"] else MUTED, "middle", 700, box=60)
        y += RH
    line(c, CX, y0 - 4, CX, y0 + len(rows) * RH - 4, LINE, 1, 0.9)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 11b. product segments: outcomes of the player rows cited, and the gap rows cited
def fig_segments(lang):
    T = tt(lang)
    ctx = Ctx()
    en = page_sections("PRODUCT_SEGMENTS", "en")
    ru = page_sections("PRODUCT_SEGMENTS", lang) if lang == "ru" else en
    if [s[0] for s in en] != [s[0] for s in ru]:
        raise SystemExit("PRODUCT_SEGMENTS: EN and RU headings differ")
    rows = []
    for (num, _, body), (_, title, _) in zip(en, ru):
        ids = cited_ids(ctx, body)
        pl = sorted((i for i in ids if i in PLY), key=lambda i: (OUTCOME_ORDER.index(PLY[i]["outcome"]), i))
        gp = sorted((i for i in ids if i in GAP), key=lambda i: ([c for c, _ in GAP_CLASSES].index(gap_class(GAP[i]["result"])), i))
        rows.append(dict(num=num.rstrip("."), name=title, pl=pl, gp=gp))
    for r in rows:      # one class per row, in the class order (the marks of a class sit together)
        r["pl"] = sorted(r["pl"], key=lambda i: ([k[0] for k in OUT5].index(OUT5_OF[PLY[i]["outcome"]]), i))
        r["gp"] = sorted(r["gp"], key=lambda i: ([k[0] for k in GAP3].index(GAP3_OF[gap_class(GAP[i]["result"])]), i))
    allp = [i for r in rows for i in r["pl"]]
    allg = [i for r in rows for i in r["gp"]]
    oc = Counter(OUT5_OF[PLY[i]["outcome"]] for i in allp)
    gc = Counter(GAP3_OF[gap_class(GAP[i]["result"])] for i in allg)
    none_p = sum(1 for r in rows if not r["pl"])
    known = len(allp) - oc["unknown"]
    take = T("%d segments cite %d player rows: %d with a known outcome, %d unknown; %d segments cite none. They also cite %d gap rows: %d closed or partly closed, %d checked but still open, %d unknown. Rows, not companies, and not a sample of any segment.",
             "%d сегментов цитируют %d строк игроков: у %d исход известен, у %d неизвестен; %d сегмента не цитируют ни одной. Они цитируют и %d строки пробелов: %d закрыты полностью или частично, %d проверены, но открыты, %d неизвестны. Это строки, а не компании, и не выборка сегмента.") % (
        len(rows), len(allp), known, oc["unknown"], none_p, len(allg), gc["closed"], gc["open"], gc["unknown"])
    phone = W < 600
    X0, X1 = 24, W - 24
    LW = 0 if phone else 300                 # segment-name column (desktop)
    BX = X0 if phone else X0 + LW + 16       # "players 37" / "gaps 35" label
    LBW = 118                                # width of that label
    MX = BX + LBW                            # first mark
    R, P = 7.5, 19                           # mark radius (15 units = 12.2 px on a 390 phone) and pitch
    PER = int((X1 - MX - R) // P) + 1

    def mark(c, shape, cx, cy, col, hollow):
        c.add(glyph(shape, cx, cy, col, R - (2 if shape == "diamond" else 1 if shape.startswith("tri") else 0), hollow))

    def legend(c, y, head, classes, cnt):
        y = val_caps(c, X0, y, head, X1 - X0)
        cx = X0
        for k in classes:
            if not cnt[k[0]]:
                continue
            lab = "%s: %d" % (k[5] if lang == "en" else k[6], cnt[k[0]])
            w_ = 26 + text_width(lab, FS_SMALL) + 30
            if cx > X0 and cx + w_ - 30 > X1:
                cx, y = X0, y + 26
            mark(c, k[3], cx + 9, y - 5, k[2], k[4])
            put(c, cx + 26, y, lab, FS_SMALL, INK, box=X1 - cx - 26)
            cx += w_
        return y + 30

    def marks_line(c, y, word, ids, cls_of, classes):
        """'word N' and one mark per row, wrapped at PER marks; returns the y under the last line."""
        put(c, BX, y + 5, word, FS_MIN, MUTED, box=LBW - 40)
        put(c, MX - 14, y + 5, str(len(ids)), FS_SMALL, INK if ids else MUTED, "end", 700, box=40)
        if not ids:
            put(c, MX, y + 5, T("none cited", "не процитировано"), FS_MIN, MUTED, box=X1 - MX)
        sty = {k[0]: k for k in classes}
        for j, i in enumerate(ids):
            k = sty[cls_of(i)]
            mark(c, k[3], MX + R + (j % PER) * P, y + (j // PER) * 22, k[2], k[4])
        return y + max(0, (len(ids) - 1) // PER) * 22 + 26

    def draw(c):
        y = banner(c, 106, take) + 12
        y = legend(c, y + 8, T("PLAYER ROWS BY RECORDED OUTCOME", "СТРОКИ ИГРОКОВ ПО ЗАПИСАННОМУ ИСХОДУ"), OUT5, oc)
        y = legend(c, y + 4, T("GAP ROWS BY RESULT", "СТРОКИ ПРОБЕЛОВ ПО РЕЗУЛЬТАТУ"), GAP3, gc)
        y = lines_put(c, X0, y - 4, T("One mark per register row the page cites in the segment.", "Один знак - одна строка реестра, процитированная в сегменте."),
                      X1 - X0, FS_MIN, MUTED) + 8
        for k, r in enumerate(rows):
            nm = wrap("%s. %s" % (r["num"], re.sub(r"(\d) (?=\w)", "\\1" + NB, cut_name(r["name"], FS_MIN, 10 ** 4))), FS_SMALL,
                      (X1 - X0 - 16) if phone else LW - 8, phone)
            top = y
            if phone:
                ty = y + 22
                for ln in nm:
                    put(c, X0 + 8, ty, ln, FS_SMALL, INK, "start", 700, box=X1 - X0 - 16)
                    ty += 21
                yy = ty + 6
            else:
                yy = y + 22
            yy = marks_line(c, yy, T("players", "игроки"), r["pl"], lambda i: OUT5_OF[PLY[i]["outcome"]], OUT5)
            yy = marks_line(c, yy, T("gaps", "пробелы"), r["gp"], lambda i: GAP3_OF[gap_class(GAP[i]["result"])], GAP3)
            if not phone:
                ty = top + 27
                for ln in nm:
                    put(c, X0 + 8, ty, ln, FS_SMALL, INK, box=LW - 8)
                    ty += 20
                yy = max(yy, ty)
            y = yy + 4
            if k % 2 == 0:          # zebra band, drawn over the row at 3.5 % (text contrast barely changes)
                rect(c, X0 - 4, top + 2, X1 - X0 + 8, y - top - 4, INK, 0.035, rx=6)
        return y
    probe = Canvas(W, 10, "p", "p")
    ch = draw(probe) + 12
    cap = cap4(ctx, lang, "player rows and gap rows cited in each section of PRODUCT_SEGMENTS.md, by recorded outcome and by gap result",
               "строки игроков и пробелов, процитированные в каждом разделе PRODUCT_SEGMENTS.md, по записанному исходу и по результату пробела",
               lambda i: i in PLY or i in GAP)
    fl = footer_lines(cap, status_counts(ctx, lang, lambda i: i in PLY), lang)
    H = ch + foot_h(fl)
    cw = lambda cls, cnt: ", ".join("%s %d" % (k[5] if lang == "en" else k[6], cnt[k[0]]) for k in cls if cnt[k[0]])
    desc = T("Per product segment: player rows cited by recorded outcome, and gap rows cited by result. ", "По сегментам продуктов: процитированные строки игроков по исходу и строки пробелов по результату. ") + "; ".join(
        ("%s: %d player rows (%s), %d gap rows (%s)" if lang == "en" else "%s: строк игроков %d (%s), строк пробелов %d (%s)") % (
            r["name"], len(r["pl"]), cw(OUT5, Counter(OUT5_OF[PLY[i]["outcome"]] for i in r["pl"])) or "-",
            len(r["gp"]), cw(GAP3, Counter(GAP3_OF[gap_class(GAP[i]["result"])] for i in r["gp"])) or "-") for r in rows) + ". " + take
    c = make_canvas(H, T("Product segments: recorded outcomes and open gaps", "Сегменты: исходы игроков и пробелы"),
                    T("One mark per register row the page cites in each segment", "Один знак на строку реестра, процитированную в сегменте"),
                    T("SEGMENTS", "СЕГМЕНТЫ"), desc)
    draw(c)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 11c. valuation reconciliation: assumption paragraphs by group and by repository-claim check result
MIXED = "mixed"
NOCLAIM = "none"
OTHER_OPEN = "other"
VERDICT_COL = [GREEN, T1, BLOCKED, PLANNED, VIOLET]  # page order: supported, partly supported, contradicted, no evidence, owner assumption


def verdict_words(name, lang, lead):
    """The page's own verdict vocabulary: the italic words of its 'Verdict words' paragraph, in order."""
    t = page_body(name, lang)
    m = re.search(r"^\*\*%s\.\*\*(.*)$" % re.escape(lead), t, re.M)
    words = re.findall(r"\*([^*]+)\*:", m.group(1)) if m else []
    if len(words) != len(VERDICT_COL):
        raise SystemExit("VERDICT WORDS NOT FOUND in %s (%s): expected %d italic words, found %r" % (name, lang, len(VERDICT_COL), words))
    return words


# the claim-check classes of the valuation figure: each register check_result falls in exactly one class
# (key, check results, colour, fill style, EN word, RU word); the bar order is this order
VAL_CLASSES = [("ok", ("consistent",), GREEN, "solid", "consistent with a source", "согласуется с источником"),
               ("bad", ("contradicted",), BLOCKED, "solid", "contradicted by a source", "опровергается источником"),
               ("open", ("unconfirmed", "not_comparable"), PLANNED, "hatch", "not confirmed", "не подтверждено"),
               ("todo", ("not_checked",), PLANNED, "dash", "not yet checked", "ещё не проверено"),
               ("none", (), MUTED, "track", "cites no claim row", "строка заявления не указана")]
VAL_RANK = ["contradicted", "unconfirmed", "not_comparable", "not_checked", "consistent"]   # least supportive first
if set(VAL_RANK) != set(md.CHECK_RESULTS) or {r for k in VAL_CLASSES for r in k[1]} != set(md.CHECK_RESULTS):
    raise SystemExit("check_result vocabulary changed in market_data.py: update VAL_CLASSES / VAL_RANK")
VAL_OF = {r: k[0] for k in VAL_CLASSES for r in k[1]}
VAL_MARK = {"ok": "\u2713", "bad": "\u00d7"}
VAL_HATCH = ("<defs><pattern id='vhatch' width='8' height='8' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'>"
             "<rect width='8' height='8' fill='%s' fill-opacity='0.30'/><line x1='0' y1='0' x2='0' y2='8' stroke='%s' "
             "stroke-width='2.5'/></pattern></defs>" % (PLANNED, PLANNED))


def val_seg(c, x, y, w, h, cls, n, show=True):
    """One bar segment of the valuation figure in its class's fill style; its count (with the mark) where it fits."""
    k = next(v for v in VAL_CLASSES if v[0] == cls)
    col, style = k[2], k[3]
    if style == "solid":
        rect(c, x, y, w, h, col, 0.92, BG0, 1, 2)
    elif style == "hatch":
        rect(c, x, y, w, h, "url(#vhatch)", 1, col, 1.6, 2)
    elif style == "dash":
        rect(c, x + 1, y + 1, w - 2, h - 2, col, 0.10, col, 1.8, 2, "5 3")
    else:
        rect(c, x + 0.5, y + 0.5, w - 1, h - 1, col, 0.10, col, 1, 2)
    if not show:
        return
    s = ("%s%s%d" % (VAL_MARK[cls], NB, n)) if cls in VAL_MARK else str(n)
    tw_ = text_width(s, FS_SMALL, True)
    if tw_ + 8 > w:
        return
    if style == "hatch":
        rect(c, x + w / 2 - tw_ / 2 - 4, y + h / 2 - 10, tw_ + 8, 20, BG0, 0.9, "none", 0, 3)
    put(c, x + w / 2, y + h / 2 + 5.5, s, FS_SMALL, BG0 if style == "solid" else INK, "middle", 800, box=w)


def val_swatch(c, x, cy, cls):
    val_seg(c, x, cy - 8, 26, 16, cls, 0, show=False)


def val_caps(c, x, y, s, width):
    """A small-caps zone heading (bold, tracked), wrapped; returns the y after it."""
    for ln in wrap(s, FS_MIN, width * 0.88, True):
        put(c, x, y, ln, FS_MIN, MUTED, "start", 700, box=width, spacing=1.2)
        y += 21
    return y


def fig_valuation(lang):
    T = tt(lang)
    ctx = Ctx()
    en = page_sections("VALUATION_RECONCILIATION", "en", "###", r"6\.\d")
    ru = page_sections("VALUATION_RECONCILIATION", lang, "###", r"6\.\d") if lang == "ru" else en
    if [s[0] for s in en] != [s[0] for s in ru]:
        raise SystemExit("VALUATION_RECONCILIATION: EN and RU section 6 headings differ")
    vw_en = verdict_words("VALUATION_RECONCILIATION", "en", "Verdict words")
    vw = verdict_words("VALUATION_RECONCILIATION", lang, "Verdict words" if lang == "en" else "Слова вердикта")
    by_len = sorted(range(len(vw_en)), key=lambda k: -len(vw_en[k]))
    groups = []
    for (num, _, body), (_, title, _) in zip(en, ru):
        paras = [m for m in re.finditer(r"^\*\*(.+?)\*\*(.*)$", body, re.M) if "VAL:" in m.group(1)]
        if not paras:
            raise SystemExit("VALUATION_RECONCILIATION %s: no assumption paragraphs found" % num)
        cnt, opn = Counter(), Counter()
        for m in paras:
            ids = [i for i in cited_ids(ctx, m.group(0)) if i in CLM]
            res = {CLM[i]["check_result"] for i in ids}
            bad = res - set(md.CHECK_RESULTS)
            if bad:
                raise SystemExit("unknown check_result %s" % bad)
            cnt[NOCLAIM if not res else VAL_OF[next(r for r in VAL_RANK if r in res)]] += 1
            lead = m.group(2).strip().lower()
            hit = next((k for k in by_len if lead.startswith(vw_en[k].lower())), None)
            opn[OTHER_OPEN if hit is None else hit] += 1
        groups.append(dict(num=num, name=title, n=len(paras), cnt=cnt, opn=opn))
    tot, otot = Counter(), Counter()
    for g_ in groups:
        tot.update(g_["cnt"])
        otot.update(g_["opn"])
    n_all = sum(g_["n"] for g_ in groups)
    keys = [k[0] for k in VAL_CLASSES]
    cnt_key = lambda k: NOCLAIM if k == "none" else k
    word = {k[0]: k[4] if lang == "en" else k[5] for k in VAL_CLASSES}
    oorder = list(range(len(vw))) + [OTHER_OPEN]
    oword = lambda k: T("Opens otherwise", "Иное начало") if k == OTHER_OPEN else vw[k]
    n_cite = n_all - tot[NOCLAIM]
    take = T("%d of %d assumption paragraphs cite no checked repository claim. Of the %d that do: %s.",
             "%d из %d абзацев о допущениях не ссылаются ни на одно проверенное заявление репозитория. Из %d остальных: %s.") % (
        tot[NOCLAIM], n_all, n_cite, ", ".join(("%d %s" if lang == "en" else "%s: %d") % ((tot[k], word[k]) if lang == "en" else (word[k], tot[k]))
                                               for k in keys if k != "none"))
    cap = cap4(ctx, lang, "assumption paragraphs of section 6 of VALUATION_RECONCILIATION.md (paragraphs that name a VAL line), classed by the check result of the repository-claim rows they cite and by the verdict word they open with",
               "абзацы о допущениях раздела 6 VALUATION_RECONCILIATION.md (абзацы, называющие строку VAL), по результату проверки цитируемых ими строк заявлений репозитория и по слову вердикта в начале",
               lambda i: i in CLM)
    cap = {k: v.replace("(ids ", "(claim rows ").replace("(id ", "(строки заявлений ") for k, v in cap.items()}
    st = T("Status - check results are the register's own (consistent; contradicted; unconfirmed and not comparable = not confirmed; not checked), "
           "the verdict words are the page's own; neither is a valuation.",
           "Статус - результаты проверки взяты из реестра (согласуется; опровергается; не подтверждено и несопоставимо = не подтверждено; не проверено), "
           "слова вердикта - со страницы; ни то, ни другое не является оценкой стоимости.")
    fl = footer_lines(cap, st, lang)
    desc = T("Assumption paragraphs by group and by the least supportive check result of the claim rows they cite; then by the verdict word they open with. ",
             "Абзацы о допущениях по группам и по наименее благоприятному результату проверки цитируемых строк заявлений; затем по слову вердикта в начале. ") + "; ".join(
        "%s: %d (%s)" % (g_["name"], g_["n"], ", ".join("%s %d" % (word[k], g_["cnt"][cnt_key(k)]) for k in keys if g_["cnt"][cnt_key(k)]))
        for g_ in groups) + ". " + T("Verdict words: ", "Слова вердикта: ") + ", ".join(
        "%s %d" % (oword(k), otot[k]) for k in oorder) + ". " + take
    phone = W < 600
    X0, X1 = 24, W - 24

    def draw(c):
        c.add(VAL_HATCH)
        y = banner(c, 106, take) + 10
        # zone 1: all paragraphs, one bar, direct labels under it
        y = val_caps(c, X0, y + 8, T("WHAT THE CITED CLAIM CHECKS SAY", "ЧТО ПОКАЗЫВАЮТ ПРОВЕРКИ ЗАЯВЛЕНИЙ"), X1 - X0)
        y = lines_put(c, X0, y, T("All %d paragraphs; each is counted once, by the least supportive result among the claim rows it cites.",
                                  "Все %d абзацев; каждый учтён один раз - по наименее благоприятному результату среди цитируемых строк заявлений.") % n_all,
                      X1 - X0, FS_MIN, MUTED) + 2
        x = X0
        for k in keys:
            n_ = tot[cnt_key(k)]
            if n_:
                w_ = n_ * (X1 - X0) / n_all
                val_seg(c, x, y, w_, 34, k, n_)
                x += w_
        y += 34 + 28
        cx = X0
        for k in keys:
            lab = "%s: %d" % (word[k], tot[cnt_key(k)])
            w_ = 34 + text_width(lab, FS_SMALL, True) + 28
            if cx > X0 and cx + w_ - 28 > X1:
                cx, y = X0, y + 28
            val_swatch(c, cx, y - 5, k)
            put(c, cx + 34, y, lab, FS_SMALL, INK, "start", 700, box=X1 - cx - 34)
            cx += w_
        y += 22
        # zone 2: by group, one common scale
        y = val_caps(c, X0, y + 14, T("BY GROUP (PAGE HEADING)", "ПО ГРУППАМ (ЗАГОЛОВКИ СТРАНИЦЫ)"), X1 - X0)
        mx = max(g_["n"] for g_ in groups)
        LW = 0 if phone else 360
        BX = X0 if phone else X0 + LW + 16
        nw = text_width(str(mx), FS_SMALL, True) + 12
        sc = (X1 - BX - nw) / mx
        y += 4
        for g_ in groups:
            lab = "%s %s" % (g_["num"], g_["name"])
            nm = wrap(lab, FS_SMALL, (X1 - X0) if phone else LW)
            if not phone and len(nm) > 2:
                raise SystemExit("group name needs more than two lines: %r" % lab)
            if phone:
                for ln in nm:
                    put(c, X0, y + 16, ln, FS_SMALL, INK, box=X1 - X0)
                    y += 21
                yb = y + 2
            else:
                ty = y + 23 - 10 * (len(nm) - 1)
                for ln in nm:
                    put(c, X0, ty, ln, FS_SMALL, INK, box=LW)
                    ty += 20
                yb = y + 4
            x = BX
            for k in keys:
                n_ = g_["cnt"][cnt_key(k)]
                if n_:
                    val_seg(c, x, yb, n_ * sc, 26, k, n_)
                    x += n_ * sc
            put(c, x + 8, yb + 19, str(g_["n"]), FS_SMALL, INK, "start", 700, box=nw)
            y = yb + 26 + (14 if phone else 12)
        # zone 3: the page's own verdict word, a separate reading
        y += 12
        top = y
        PADT = 16
        ty = val_caps(c, X0 + PADT, y + 28, T("THE PAGE'S OWN VERDICT WORD", "СОБСТВЕННОЕ СЛОВО ВЕРДИКТА СТРАНИЦЫ"), X1 - X0 - 2 * PADT)
        ty = lines_put(c, X0 + PADT, ty, T("The word each paragraph opens with: a second, separate reading of the same %d paragraphs.",
                                           "Слово, с которого начинается абзац: второе, отдельное прочтение тех же %d абзацев.") % n_all,
                       X1 - X0 - 2 * PADT, FS_MIN, MUTED)
        ncol = 2 if phone else len(oorder)
        cw = (X1 - X0 - 2 * PADT) / ncol
        rows_y = ty + 6
        nl = max(len(wrap(oword(k), FS_SMALL, cw - 12)) for k in oorder)
        cell_h = 50 + 21 * (nl - 1) + 16
        for j, k in enumerate(oorder):
            cx = X0 + PADT + (j % ncol) * cw
            cy = rows_y + (j // ncol) * cell_h
            put(c, cx, cy + 26, str(otot[k]), 26, INK if otot[k] else MUTED, "start", 800, box=cw - 8)
            lines_put(c, cx, cy + 50, oword(k), cw - 12, FS_SMALL, MUTED)
        y = rows_y + ((len(oorder) + ncol - 1) // ncol) * cell_h
        return y, top

    probe = Canvas(W, 10, "p", "p")
    yend, top = draw(probe)
    ch = yend + 24
    H = ch + foot_h(fl)
    c = make_canvas(H, T("Valuation assumptions: what the claim checks say", "Допущения оценки: что показывают проверки заявлений"),
                    T("Assumption paragraphs of section 6, by the check result of the claims they cite", "Абзацы о допущениях раздела 6 по результату проверки цитируемых заявлений"),
                    T("ASSUMPTIONS", "ДОПУЩЕНИЯ"), desc)
    rect(c, X0, top, X1 - X0, yend - top, PANEL, 1, LINE, 1.2, 12)
    draw(c)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 11d. claim checks: what the repository called each claim, against the check result
STATUS_RU = {"NOT VERIFIED (per the page's own evidence table)": "NOT VERIFIED (по собственной таблице доказательств страницы)",
             "presented as sourced": "представлено как подтверждённое источником", "model": "модель", "owner-stated": "заявлено владельцем",
             "judgement": "оценочное суждение"}
STATUS_EN = {"NOT VERIFIED (per the page's own evidence table)": "NOT VERIFIED (per the page's own evidence table)"}


def fig_claim_matrix(lang):
    T = tt(lang)
    ctx = Ctx()
    for i in CLM:
        ctx.g(i)
    for r in CLM.values():       # the rows each check rests on (they are the same ones the existing claim-checks figure draws from)
        for j in re.findall(r"R\d+-[PGV]?\d+|D\d+|S\d+", r["check_rows"]):
            ctx.g(j)
    stats = []
    for r in CLM.values():
        if r["repo_status"] not in stats:
            stats.append(r["repo_status"])
    for s in stats:
        if s not in STATUS_RU:
            raise SystemExit("repo_status %r has no Russian wording in STATUS_RU" % s)
    stats.sort(key=lambda s: (-len([1 for r in CLM.values() if r["repo_status"] == s]), s))
    cell = {(s, k): [i for i, r in CLM.items() if r["repo_status"] == s and r["check_result"] == k] for s in stats for k in md.CHECK_RESULTS}
    colsum = {k: sum(len(cell[(s, k)]) for s in stats) for k in md.CHECK_RESULTS}
    n = len(CLM)
    cword = lambda k: k.replace("_", " ") if lang == "en" else term(k, lang)     # words, never register codes (r5)
    take = T("%d repository claims: %s. Of the %d claims the repository presents as sourced, %d are consistent, %d unconfirmed and %d contradicted; %d judgement and model claims were not checked. A check result compares a claim with register rows; it does not rate the project.",
             "%d заявлений репозитория: %s. Из %d заявлений, представленных как подтверждённые источником, согласуются с реестрами %d, не подтверждены %d, опровергнуто %d; суждения и модели (%d) не проверялись. Результат проверки сравнивает заявление со строками реестров и не оценивает проект.") % (
        n, ", ".join("%s %d" % (cword(k), colsum[k]) for k in md.CHECK_RESULTS if colsum[k]),
        len([i for i, r in CLM.items() if r["repo_status"] == "presented as sourced"]),
        len(cell[("presented as sourced", "consistent")]), len(cell[("presented as sourced", "unconfirmed")]), len(cell[("presented as sourced", "contradicted")]),
        sum(len(cell[(s, "not_checked")]) for s in stats if s in ("judgement", "model")))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    cols = [k for k in md.CHECK_RESULTS if colsum[k]]        # an all-zero result gets no column; the vocabulary stays in the desc
    LW = 280
    CW = (W - 48 - LW) // len(cols)
    x0 = 24 + LW
    y_head = 96 + th + 22
    rowh = []
    for s in stats:
        mh = max(len(wrap(", ".join(cell[(s, k)]), FS_SMALL, CW - 16)) for k in cols)
        lh = len(wrap(STATUS_EN.get(s, s) if lang == "en" else STATUS_RU[s], FS_SMALL, LW - 16, True))
        rowh.append(max(52 + 0, 14 + 40 + (mh - 1) * 20 if mh else 52, 14 + 20 * lh) )
    hdr = {k: wrap(cword(k), FS_MIN, CW - 30, True) for k in cols}       # a column head may wrap (RU words)
    y0 = y_head + 40 + 18 * (max(len(v) for v in hdr.values()) - 1)
    ch = y0 + sum(rowh) + 12 + 40
    cap = cap4(ctx, lang, "the %d rows of MARKET_REPO_CLAIMS.csv, by the repository's status and the check result" % n,
               "%d строк MARKET_REPO_CLAIMS.csv по статусу в репозитории и результату проверки" % n, lambda i: i in CLM)
    zero = [cword(k) for k in md.CHECK_RESULTS if not colsum[k]]
    fl = footer_lines(cap, ("Status \u2013 statuses and check results are the registers' own words%s; a check compares a claim with register rows, it is not a valuation."
                            % ("; no claim is %s" % ", ".join(zero) if zero else "")
                            if lang == "en" else "Статус \u2013 статусы и результаты проверки даны словами реестра%s; проверка сравнивает заявление со строками реестров, а не оценивает стоимость."
                            % ("; результата «%s» нет ни у одного заявления" % "», «".join(zero) if zero else "")), lang)
    H = ch + foot_h(fl)
    desc = T("Repository claims by status in the repository and by check result. ", "Заявления репозитория по статусу в репозитории и по результату проверки. ") + "; ".join(
        "%s: %s" % (s if lang == "en" else STATUS_RU[s], ", ".join("%s %s" % (cword(k), "+".join(cell[(s, k)])) for k in cols if cell[(s, k)])) for s in stats) + ". " + take
    c = make_canvas(H, T("Repository claims: status stated against check result", "Заявления репозитория: статус и проверка"),
                    T("Claim ids by the repository's own status (rows) and the check result (columns)", "Id заявлений: статус в репозитории (строки) и результат проверки (столбцы)"),
                    T("CLAIM CHECKS", "ПРОВЕРКА ЗАЯВЛЕНИЙ"), desc)
    banner(c, 106, take)
    put(c, 24, y_head + 18, T("repository's own status", "статус в репозитории"), FS_MIN, MUTED, box=LW - 10)
    for j, k in enumerate(cols):
        cx = x0 + j * CW
        c.add(glyph("square", cx + 14, y_head + 12, CHECK_COL[k], 6, k == "not_checked"))
        for i_, ln in enumerate(hdr[k]):
            put(c, cx + 28, y_head + 18 + 18 * i_, ln, FS_MIN, INK, "start", 700, box=CW - 30)
    y = y0
    for r_, s in enumerate(stats):
        h = rowh[r_]
        if r_ % 2 == 0:
            rect(c, 20, y - 6, W - 40, h, INK, 0.035, rx=4)
        yy = y + 14
        for ln in wrap(STATUS_EN.get(s, s) if lang == "en" else STATUS_RU[s], FS_SMALL, LW - 16, True):
            put(c, 24, yy, ln, FS_SMALL, INK, "start", 700, box=LW - 16)
            yy += 20
        for j, k in enumerate(cols):
            ids = cell[(s, k)]
            cx = x0 + j * CW
            if not ids:
                put(c, cx + 14, y + 16, "\u2013", FS_SMALL, MUTED, box=CW - 20)    # an empty cell, as on the phone (zeros left out)
                continue
            put(c, cx + 14, y + 16, str(len(ids)), FS_KICKER, CHECK_COL[k], "start", 800, box=CW - 20)
            yy = y + 38
            for ln in wrap(", ".join(ids), FS_SMALL, CW - 16):
                put(c, cx + 14, yy, ln, FS_SMALL, MUTED, box=CW - 16)
                yy += 20
        y += h
    line(c, 24, y - 2, W - 24, y - 2, LINE, 1, 0.9)
    put(c, 24, y + 24, T("all %d claims" % n, "все %d заявлений" % n), FS_SMALL, INK, "start", 700, box=LW - 16)
    for j, k in enumerate(cols):
        put(c, x0 + j * CW + 14, y + 24, str(colsum[k]), FS_KICKER, CHECK_COL[k], "start", 800, box=CW - 20)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 11e. the hub: known and unknown outcomes per market
def fig_outcome_cover(lang):
    T = tt(lang)
    ctx = Ctx()
    per = {}
    for i in PLY:
        r = ctx.g(i)
        per.setdefault(r["market_id"], Counter())[r["outcome"]] += 1
    for m in per:
        if m not in REG_BY:
            raise SystemExit("player market %s is not in the registry" % m)
    tot = {m: sum(c_.values()) for m, c_ in per.items()}
    kn = {m: tot[m] - per[m]["unknown"] for m in per}
    order = sorted(per, key=lambda m: (-kn[m] / tot[m], -tot[m], rname(m, "en")))
    allk, alln = sum(kn.values()), sum(tot.values())
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    nm0 = [m for m in per if kn[m] == 0]
    lo, hi = min(100.0 * kn[m] / tot[m] for m in per), max(100.0 * kn[m] / tot[m] for m in per)
    take = T("%d of %d player rows have a recorded outcome (%d markets). Rows, not companies: a company can occupy several rows. Per market, the known outcomes are %s to %s of its rows. Companies that publish accounts are easier to classify, so the known outcomes are not a sample of any market.",
             "У %d из %d строк игроков записан исход (%d рынков). Строки, а не компании: компания может занимать несколько строк. По рынкам известные исходы составляют от %s до %s строк рынка. Компании, публикующие отчётность, классифицировать легче, поэтому известные исходы - не выборка рынка.") % (
        allk, alln, len(per), pct(lo, lang), pct(hi, lang))
    c5 = {m: Counter() for m in per}
    for m in per:
        for o, n_ in per[m].items():
            c5[m][OUT5_OF[o]] += n_
    a5 = Counter()
    for m in per:
        a5.update(c5[m])
    keys = [k[0] for k in OUT5]
    sty = {k[0]: k for k in OUT5}
    word = lambda k: sty[k][5] if lang == "en" else sty[k][6]
    phone = W < 600
    X0, X1 = 24, W - 24
    NW = 0 if phone else 420                         # market-name column (desktop)
    RW = text_width("00 / 00", FS_SMALL, True) + 16  # "known / rows" column
    BX = X0 if phone else X0 + NW + 12
    mxr = max(tot.values())
    UNIT = (X1 - RW - BX) / mxr
    BH = 22

    def seg(c, x, y, w, k, n_, show=True):
        """A bar segment in its class's fill style (solid / striped / light with an edge / dashed outline); count where it fits."""
        if k == "profitable" or k == "noacc":
            rect(c, x, y, w, BH, sty[k][2], 0.92, BG0, 1, 2)
            tc = BG0
        elif k == "trouble":
            rect(c, x, y, w, BH, "url(#ostripe)", 1, BG0, 1, 2)
            tc = BG0
        elif k == "deal":
            rect(c, x + 0.8, y + 0.8, w - 1.6, BH - 1.6, TEAL, 0.45, TEAL, 1.6, 2)
            tc = INK
        else:
            rect(c, x + 0.8, y + 0.8, w - 1.6, BH - 1.6, PLANNED, 0.0, PLANNED, 1.4, 2, "4 3")
            tc = INK
        if not show:
            return
        s = str(n_)
        tw_ = text_width(s, FS_MIN, True)
        if tw_ + 8 > w:
            return
        if tc is None:
            rect(c, x + w / 2 - tw_ / 2 - 4, y + 2, tw_ + 8, BH - 4, BG0, 0.9, "none", 0, 3)
            tc = INK
        put(c, x + w / 2, y + BH / 2 + 5, s, FS_MIN, tc, "middle", 800, box=w)

    def draw(c):
        c.add("<defs><pattern id='ostripe' width='8' height='8' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'>"
              "<rect width='8' height='8' fill='%s'/><line x1='0' y1='0' x2='0' y2='8' stroke='%s' stroke-width='2' stroke-opacity='0.4'/>"
              "</pattern></defs>" % (BLOCKED, BG0))
        y = banner(c, 106, take) + 14
        cx = X0
        for k in keys:
            if not a5[k]:
                continue
            lab = "%s: %d" % (word(k), a5[k])
            w_ = 34 + text_width(lab, FS_SMALL) + 28
            if cx > X0 and cx + w_ - 28 > X1:
                cx, y = X0, y + 28
            seg(c, cx, y - 16, 26, k, 0, False)
            put(c, cx + 34, y, lab, FS_SMALL, INK, box=X1 - cx - 34)
            cx += w_
        y = lines_put(c, X0, y + 28, T("One bar per market, one unit per player row; the number on a segment is its row count. Sorted by the share of rows with a known outcome.",
                                       "Одна полоса на рынок, одна единица на строку игрока; число на отрезке - число строк. Порядок - по доле строк с известным исходом."),
                      X1 - X0, FS_MIN, MUTED) + 4
        put(c, X1, y + 4, T("known / rows", "известно / строк"), FS_MIN, MUTED, "end", box=200)
        y += 14
        for k, m in enumerate(order):
            top = y
            name = short_name(rname(m, lang), FS_SMALL, (X1 - X0 - 8) if phone else NW - 8)
            if phone:
                put(c, X0 + 4, y + 18, name, FS_SMALL, INK, box=X1 - X0 - 8)
                yb = y + 26
            else:
                put(c, X0 + 4, y + 21, name, FS_SMALL, INK, box=NW - 8)
                yb = y + 5
            x = BX
            for key in keys:
                n_ = c5[m][key]
                if n_:
                    seg(c, x, yb, n_ * UNIT, key, n_)
                    x += n_ * UNIT
            put(c, X1, yb + BH - 5, "%d / %d" % (kn[m], tot[m]), FS_SMALL, INK, "end", 700, box=RW)
            y = yb + BH + (10 if phone else 5)
            if k % 2 == 0:
                rect(c, X0 - 4, top + 1, X1 - X0 + 8, y - top - 2, INK, 0.035, rx=4)
        return y

    cap = cap4(ctx, lang, "the outcome column of every row of MARKET_PLAYERS.csv, per market", "столбец outcome каждой строки MARKET_PLAYERS.csv по рынкам",
               lambda i: True)
    cap = {k: v.replace("(ids ", "(player rows ").replace("(id ", "(строки игроков ") for k, v in cap.items()}
    fl = footer_lines(cap, status_counts(ctx, lang), lang)
    probe = Canvas(W, 10, "p", "p")
    ch = draw(probe) + 14
    H = ch + foot_h(fl)
    desc = T("Player rows per market by recorded outcome class (%s), known and unknown. " % ", ".join("%s %d" % (word(k), a5[k]) for k in keys),
             "Строки игроков по рынкам и классам исхода (%s), известные и неизвестные. " % ", ".join("%s %d" % (word(k), a5[k]) for k in keys)) + "; ".join(
        "%s: %d of %d known" % (rname(m, lang), kn[m], tot[m]) if lang == "en" else "%s: известно %d из %d" % (rname(m, lang), kn[m], tot[m]) for m in order) + ". " + take
    c = make_canvas(H, T("Recorded outcomes: %d of %d player rows", "Записанные исходы: %d из %d строк игроков") % (allk, alln),
                    T("Player rows per market, known outcome against unknown (rows)", "Строки игроков по рынкам: известный и неизвестный исход"),
                    T("OUTCOME COVERAGE", "ПОКРЫТИЕ ИСХОДАМИ"), desc)
    draw(c)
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
           ("market-company-outcomes", fig_outcomes),
           ("market-funding-routes", fig_funding), ("market-adjacent-demand", fig_demand),
           ("market-platform-rules", fig_platforms), ("market-deals", fig_deals),
           ("market-horizon", fig_horizon), ("market-time-series", fig_series),
           ("market-direction-balance", fig_balance), ("market-segment-outcomes", fig_segments),
           ("market-valuation-assumptions", fig_valuation), ("market-claim-check-results", fig_claim_matrix),
           ("market-outcome-coverage", fig_outcome_cover)]
# the registry market a new figure belongs to (None = cross-market); the first seven figures carry no such key
NEW_MARKET = {"market-anchor-figures": None, "market-cultured-meat": "cultured_meat", "market-wound-care": "wound_care",
              "market-scholarly-publishing": "scholarly_publishing", "market-defense-rd": "defense_rd",
              "market-wearable-prices": "cognitive_wearables_crystals",  "market-gaps-and-verification": None,
              "market-opposing-views": None, "market-opposing-views-positions": None, "market-regulatory-gates": None,
              "market-russian-market": None, "market-company-outcomes": None,
              "market-funding-routes": None, "market-adjacent-demand": None, "market-platform-rules": None,
              "market-deals": None, "market-horizon": None, "market-time-series": None,
              "market-direction-balance": None, "market-segment-outcomes": None, "market-valuation-assumptions": None,
              "market-claim-check-results": None, "market-outcome-coverage": None}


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
