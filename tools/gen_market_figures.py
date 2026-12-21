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
    s = head + ("register rows listed in the figure description" if lang == "en" else "строки реестров - в описании рисунка") + tail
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
                    sword("SECONDARY", lang), desc)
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
    put(c, 470, ybot + 55, T("red = spread above about %s× (rule of thumb)", "красный цвет - разброс больше примерно %s× (эмпирическое правило)")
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
    banner(c, 106, take)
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
            num_item(ctx, "R10-048", lang, label=T("Pasitka et al., 50,000 L perfusion plant", "Pasitka и др., перфузионный завод на 50\u00a0000\u00a0л"),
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
                               T("SOURCED FIGURES", "ЦИФРЫ ИЗ ИСТОЧНИКОВ"), take, INK, rows, ctx, status)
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
                               "Ни одна панель не даёт размер рынка ухода за ранами, и панели не суммируются."), col=TEAL, w=700)]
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
             P(1, T("How to read this figure", "Как читать этот рисунок"), T("scope", "границы"), note, TEAL)]]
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
                        sword("VERIFIED", lang), take, INK, rows, ctx, status)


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
    banner(c, 106, take)
    # key entry fact: ownership rule
    c.panel(24, y_rule, W - 48, rule_h, None, TEAL)
    put(c, 44, y_rule + 30, T("KEY ENTRY FACT FOR US SMALL-BUSINESS DEFENCE R&D MONEY", "КЛЮЧЕВОЙ ФАКТ О ДОПУСКЕ К ОБОРОННЫМ НИОКР ДЛЯ МАЛОГО БИЗНЕСА США"), FS_KICKER, TEAL, "start", 800, box=W - 88, spacing=0.4)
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
    claim_sub = T("C09 · stated unit price · REPOSITORY CLAIM · %s the Oura Ring 5 price (D28), %s the Sens.ai headset (D66), %s Healy Pro 'From' (D67)",
                  "C09 · заявленная цена единицы · REPOSITORY CLAIM · %s от цены Oura Ring 5 (D28), %s от Sens.ai (D66), %s от Healy Pro «От» (D67)") % (
        times(d28["value"], lang), times(d66["value"], lang), times(d67["value"], lang))
    claim_item = dict(t="hbar", label=T("Repository claim: DAAT Crystal price", "Заявление репозитория: цена DAAT Crystal"),
                      sub=claim_sub, val=float(c09["value"]), txt=plain_money(float(c09["value"]), "$", lang), kind="hollow")
    dev_items = sorted([hb(r) for r in devices] + [claim_item], key=lambda b: -b["val"])
    cry_items = sorted([hb(r) for r in crystal] + [dict(claim_item, sub=T("C09 · stated unit price · REPOSITORY CLAIM", "C09 · заявленная цена единицы · REPOSITORY CLAIM"))],
                       key=lambda b: -b["val"])
    mon_items = sorted([bar_item(ctx, r["id"], lang, label=ent_ru(r["entity"], lang), subj=sub_of(r, lang, True)) for r in monthly], key=lambda b: -b["val"])
    yr_items = sorted([bar_item(ctx, r["id"], lang, label=ent_ru(r["entity"], lang), subj=sub_of(r, lang, True)) for r in yearly], key=lambda b: -b["val"])
    left_out = [r for r in kinds.get("other_cur", [])]
    no_value = [r for r in FIG.values() if r["basis"] == "price" and not r["value"] and r["market_id"] in WEAR_MARKETS and r["unit"] == "USD"]
    for r in left_out + no_value:
        g(r["id"])
    lo_txt = "; ".join([T("%s (%s, %s)", "%s (%s, %s)") % (r["id"], ent_ru(r["entity"], lang), r["unit"]) for r in left_out] +
                       [T("%s (%s: a range, no single value)", "%s (%s: диапазон, одного значения нет)") % (r["id"], r["entity"]) for r in no_value])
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
                               "Memberships billed per month or per year are recurring charges, not purchase prices, and have their own panels; "
                               "a bundle price includes a membership period. Fees, tickets, courses and memberships sold on their own are not device prices and are left out.",
                               "Цены - за изделие в долларах; выручка - цифра компании в млн долларов. Они не нарисованы на одной шкале "
                               "и не делятся друг на друга. D28, D66 и D67 сравнивают только ценники; продукты не эквивалентны. "
                               "Членство с оплатой в месяц или в год - регулярный платёж, а не цена покупки; у него свои панели; "
                               "цена комплекта включает срок членства. Сборы, билеты, курсы и отдельное членство - не цены устройств и не показаны."), col=TEAL, w=700)]
    if lo_txt:
        note.append(dict(t="note", s=T("Not drawn: ", "Не нарисовано: ") + lo_txt + ".", col=MUTED))
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    rows = [[P(1, T("One-off price of a device or product", "Разовая цена устройства или изделия"),
               T("USD per unit; list or regular price unless the label says sale or promotional price; linear scale from 0; hollow dashed = repository's stated price",
                 "долл. США за единицу; цена по прайсу или обычная, если в подписи не указана цена распродажи или акционная; линейная шкала от 0; контур с пунктиром - заявленная репозиторием цена"), dev_items)],
            [P(2, T("Oura revenue", "Выручка Oura"), T("USD million; Oura Inc., from its filing; periods differ, see each row; own scale", "млн $; Oura Inc., по её отчётности; периоды разные, см. строки; своя шкала"), out + [ni]),
             P(1, T("Garmin Fitness segment revenue", "Выручка сегмента Fitness у Garmin"), T("USD million; one company segment; own scale", "млн $; сегмент одной компании; своя шкала"), garmin)],
            [P(2, T("Price of a crystal", "Цена кристалла"), T("USD per piece; online dealer list prices; own scale", "долл. США за штуку; прайс онлайн-дилера; своя шкала"), cry_items),
             P(1, T("Membership, per month", "Членство, в месяц"), T("USD per month; recurring, not a purchase price; own scale", "долл. США в месяц; регулярный платёж, не цена покупки; своя шкала"), mon_items),
             P(1, T("Membership, per year", "Членство, в год"), T("USD per year; recurring, not a purchase price; own scale", "долл. США в год; регулярный платёж, не цена покупки; своя шкала"), yr_items)],
            [P(1, T("How to read this figure", "Как читать этот рисунок"), T("scope", "границы"), note, TEAL)]]
    for row_ in rows:                       # a wrapped line neither starts nor ends with "·": the separator is dropped at a break
        for pn_ in row_:
            for it_ in pn_["items"]:
                for k_ in ("label", "sub", "note"):
                    if it_.get(k_):
                        it_[k_] = it_[k_].replace(" · ", SEPM)
    solid = [b for b in dev_items if b["kind"] == "solid"]
    cheapest, dearest = min(solid, key=lambda b: b["val"]), max(solid, key=lambda b: b["val"])
    take = T("The repository states a DAAT Crystal price of %s: %s the Oura Ring 5 price of %s (D28), %s the Sens.ai headset (D66) and %s Healy Pro's 'From' price (D67); "
             "device price tags run from %s%s to %s, crystal list prices from %s to %s.",
             "Репозиторий называет цену DAAT Crystal %s: это %s от цены Oura Ring 5, %s (D28), %s от Sens.ai (D66) и %s от цены Healy Pro «От» (D67); "
             "ценники устройств - от %s%s до %s, прайс кристаллов - от %s до %s.") % (
        plain_money(float(c09["value"]), "$", lang), times(d28["value"], lang), fmt_row(oura, lang), times(d66["value"], lang), times(d67["value"], lang),
        cheapest["txt"], (" (%s, %s)" % (cheapest["sale"], cheapest["id"])) if cheapest.get("sale") else "", dearest["txt"], min((b for b in cry_items if b["kind"] == "solid"), key=lambda b: b["val"])["txt"],
        max((b for b in cry_items if b["kind"] == "solid"), key=lambda b: b["val"])["txt"])
    status = stat_line("Status - ", "Статус - ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("C09: REPOSITORY CLAIM (owner-stated)", "C09: REPOSITORY CLAIM (названо владельцем)"),
                        T("D28, D66, D67: derived from C09 and a price row", "D28, D66, D67: расчёт по C09 и строке цены"), der_note(["D64", "D65"], lang)])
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
    take = T("%d register rows on %d companies named in TARGET_MARKETS; %d of the rows show a changed state or a contradicted or unconfirmed claim (highlighted). "
             "Row status: %s.",
             "%d строк реестра о %d компаниях, названных в TARGET_MARKETS; в %d строках - изменившееся состояние либо опровергнутое или неподтверждённое утверждение (выделено). "
             "Статус строк: %s.") % (len(allrows), n_co, n_hl, ", ".join("%s %d" % (sword(k, lang), cnt[k]) for k in ("VERIFIED", "SECONDARY", "UNKNOWN") if k in cnt))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_hdr = 96 + th + 26
    y_rows = y_hdr + 14
    ch = y_rows + sum(b[2] for b in mine) + 8
    sub_ctx = ctx_sub(ctx, own)
    cap, status = captions(sub_ctx, lang)
    status = stat_line("Status - row status of each company in MARKET_PLAYERS.csv: ", "Статус - статус строки каждой компании в MARKET_PLAYERS.csv: ",
                       [x["p"]["id"] for x in own], lang, [T("highlighted = state changed, or gap result CONTRADICTED / UNCONFIRMED", "выделено = состояние изменилось либо результат пробела CONTRADICTED / UNCONFIRMED")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    N = len(parts)
    desc = T("Companies named in TARGET_MARKETS, part %d of %d: ", "Компании, названные в TARGET_MARKETS, часть %d из %d: ") % (part, N) + "; ".join(
        "%s (%s)%s" % (x["p"]["player"], sword(x["p"]["status"], lang), (" - " + x["tag"]) if x["tag"] else "") for x in own) + ". " + take
    c = make_canvas(H, T("Target companies: current state (%d of %d)", "Целевые компании: текущее состояние (%d из %d)") % (part, N),
                    T("Register fact per company; highlighted = changed or contradicted", "Факт реестра по компании; выделено = изменилось или опровергнуто"),
                    T("TARGET COMPANIES", "ЦЕЛЕВЫЕ КОМПАНИИ"), desc)
    banner(c, 106, take)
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
                rect(c, 20, y - 4, W - 40, h, TEAL, 0.11, TEAL, 1.2, 4)
                rect(c, 20, y - 4, 5, h, TEAL, 1, "none", 1, 2)
            elif k % 2 == 0:
                rect(c, 20, y - 4, W - 40, h, INK, 0.035, rx=4)
            yy = y + 14
            for ln in wrap(x["p"]["player"], FS_SMALL, NAME_W, True):
                put(c, 36, yy, ln, FS_SMALL, TEAL if x["hl"] else INK, "start", 700, box=NAME_W)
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
                    put(c, sx, yy, ln, FS_MIN, TEAL, "start", 700, box=W - 24 - sx)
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
    VL = md.load("MARKET_VERIFICATION_LOG.csv")
    for r in VL:
        r["rnd"] = vlog_round(r["note"])
        r["kind"] = "view" if VIEW_ID.match(r["id"]) else "fig"
        r["base"] = r["id"].split(" ")[0]
        m = re.search(r"browser re-read ([A-Z_]+)", r["action"])
        r["reread"] = m.group(1) if m else None
        r["act"] = "removed" if r["action"].startswith("removed") else "downgraded" if r["action"].startswith("downgraded") else "kept"
    unknown_v = {r["verdict"] for r in VL} - set(VORDER)
    if unknown_v:
        raise SystemExit("new verdict classes, give them a colour and a sentence: %s" % unknown_v)
    for r in VL:               # every verdict row points at a register row, unless the row was removed
        if r["base"] not in FIG and r["base"] not in VIEW and r["act"] != "removed":
            raise SystemExit("verification row %s points at no register row" % r["id"])
    rounds = sorted({r["rnd"] for r in VL})
    groups = [(k, kind) for k in rounds for kind in ("fig", "view") if any(r["rnd"] == k and r["kind"] == kind for r in VL)]
    cnt = lambda pred, gk: sum(1 for r in VL if (r["rnd"], r["kind"]) == gk and pred(r))
    corr = Counter()
    for r in VL:
        if "corrected:" in r["action"]:
            corr.update(x.strip() for x in re.sub(r"\(.*?\)", "", r["action"].split("corrected:")[1]).split(","))
    rows = []            # (key, label, explanation, predicate, colour, indent)
    expl = {
        "CONFIRMED": T("value and quote found at the cited source", "значение и цитата найдены в указанном источнике"),
        "CONFIRMED_WITH_CORRECTION": T("figure kept; a descriptive field corrected, most often %s", "цифра сохранена; исправлено описательное поле, чаще всего %s") % ", ".join(
            "%s (%d)" % (T(k, FIELD_RU.get(k, k)), n) for k, n in corr.most_common(3) if k),
        "SOURCE_UNREACHABLE": T("the checker could not read the source; in round 3 such rows were re-read in a browser, outcomes below",
                                "проверяющий не смог прочитать источник; в раунде 3 такие строки перечитаны в браузере, итоги ниже"),
        "NOT_PRIMARY": T("figure present, but the source is not primary", "цифра есть, но источник не первичный"),
        "VALUE_MISMATCH": T("the number at the source differs from the row", "число в источнике отличается от строки"),
        "SCOPE_MISMATCH": T("the row did not match its source text", "строка не соответствует тексту источника"),
        "QUOTE_NOT_FOUND": T("the quoted sentence was not found in the source", "цитата в источнике не найдена")}
    for v in VORDER:
        if not any(r["verdict"] == v for r in VL):
            continue
        rows.append((v, v, expl[v], (lambda v: lambda r: r["verdict"] == v)(v), VCOL[v], 0))
        if v == "SOURCE_UNREACHABLE":
            outs = Counter(r["reread"] for r in VL if r["verdict"] == v)
            for o in [x for x in VORDER if outs[x]] + ([None] if outs[None] else []):
                lab = (T("→ browser re-read: %s", "→ перечитано: %s") % o) if o else T("→ no browser re-read recorded", "→ перечитывание в браузере не записано")
                rows.append(("re:%s" % o, lab, "", (lambda o: lambda r: r["verdict"] == "SOURCE_UNREACHABLE" and r["reread"] == o)(o),
                             VCOL.get(o, MUTED), 1))
    act_rows = [("kept", T("kept in the register", "оставлено в реестре"), T("status kept, or kept with a corrected field", "статус сохранён или исправлено поле"), GREEN),
                ("downgraded", T("downgraded to SECONDARY", "понижено до SECONDARY"), "", AMBER),
                ("removed", T("removed from the register", "исключено из реестра"), T("duplicates, unrelated keyword hits and mismatches; ids are in the log", "дубликаты, посторонние совпадения и расхождения; id - в журнале"), BLOCKED)]
    n_fig = sum(1 for r in VL if r["kind"] == "fig")
    ok_fig = sum(1 for r in VL if r["kind"] == "fig" and r["verdict"] == "CONFIRMED")
    su = [r for r in VL if r["verdict"] == "SOURCE_UNREACHABLE" and r["rnd"] == max(rounds)]
    su_ok = sum(1 for r in su if r["reread"] in ("CONFIRMED", "CONFIRMED_WITH_CORRECTION"))
    n_rem = sum(1 for r in VL if r["act"] == "removed")
    ks = [k for k, _ in GAP_CLASSES if k != "other" and allc[k]]
    take = T("The gap register holds %d rows (%d markets plus cross-cutting claims): %s. Verification ran in %d rounds: of %d figure checks %d were CONFIRMED; of %d round-%d sources the checker could not read, %d were confirmed on a browser re-read; %d rows were removed. The %d checks of sourced positions are counted apart.",
             "В реестре пробелов %d строк (%d рынков и сквозные заявления): %s. Проверка шла в %d раунда: из %d проверок цифр %d CONFIRMED; из %d источников раунда %d, которые проверяющий не смог прочитать, %d подтверждены при перечитывании в браузере; %d строк исключено. %d проверок позиций из источников посчитаны отдельно.") % (
        len(GAP), len([m for m in per if m != "all"]), ", ".join("%s %d" % (gap_word(k, lang), allc[k]) for k in ks) + ((T(", other %d", ", прочее %d") % allc["other"]) if allc["other"] else ""),
        len(rounds), n_fig, ok_fig, len(su), max(rounds), su_ok, n_rem, len(VL) - n_fig)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    # --- layout: gaps panel on top (full width), verdict table below
    RH = 23
    y0 = 96 + th + 16
    other_txt = T("other = %s", "прочее = %s") % ", ".join(gap_word(o, lang) for o in others) if others else ""
    leg_items, lx, ly_ = [], 42, 0                       # gap legend, wrapped inside the panel
    for k, col in GAP_CLASSES:
        if k == "other" and not others:
            continue
        lab = gap_word(k, lang) if k != "other" else T("other", "прочее")
        wd = 20 + text_width(lab, FS_MIN)
        if lx + wd > W - 42:
            lx, ly_ = 42, ly_ + 24
        leg_items.append((k, col, lab, lx, ly_))
        lx += wd + 20
    leg_h = 24 + ly_ + (block_h(other_txt, W - 84, FS_MIN) + 4 if others else 0)
    gp_h = 54 + leg_h + len(order) * RH + 14
    LBW = 470
    CX = [600 + 82 * k for k in range(len(groups))]
    TX = CX[-1] + 82
    BX0, BW = TX + 34, W - 24 - 18 - (TX + 34)
    row_h = lambda e: 26 + (block_h(e, LBW, FS_MIN) if e else 0)
    vt_h = 54 + 44 + sum(row_h(x[2]) for x in rows) + 40 + sum(row_h(x[2]) for x in act_rows) + 14
    y1 = y0 + gp_h + 12
    ch = y1 + vt_h + 12
    used = sorted({FIG[r["base"]]["retrieved_date"] for r in VL if r["base"] in FIG} | {VIEW[r["base"]]["retrieved_date"] for r in VL if r["base"] in VIEW})
    nr = {"en": {2: "two", 3: "three", 4: "four"}, "ru": {2: "два", 3: "три", 4: "четыре"}}
    cap = {"en": "Source: MARKET_GAPS.csv, rows %s (all %d); MARKET_VERIFICATION_LOG.csv, all %d verdict rows (%s rounds); retrieved %s." % (idspan(list(GAP)), len(GAP), len(VL), nr["en"].get(len(rounds), len(rounds)), fmt_dates(used, "en")),
           "ru": "Источник: MARKET_GAPS.csv, строки %s (все %d); MARKET_VERIFICATION_LOG.csv, все %d строк вердиктов (%s раунда); получено %s." % (idspan(list(GAP)), len(GAP), len(VL), nr["ru"].get(len(rounds), len(rounds)), fmt_dates(used, "ru"))}
    status = T("Status - register bookkeeping, not market figures: gap rows counted by result; verification verdicts and actions counted as logged.",
               "Статус - учёт по реестрам, а не рыночные цифры: пробелы сосчитаны по результату; вердикты и действия проверки - как записаны в журнале.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Open gaps per market and verification verdicts by round. ", "Открытые пробелы по рынкам и вердикты проверки по раундам. ") + take + " " + "; ".join(
        "%s: %s" % (lab, sum(1 for r in VL if pred(r))) for _, lab, _, pred, _, _ in rows)
    c = make_canvas(H, T("What is still unknown, and how figures were checked", "Что неизвестно и как проверялись цифры"),
                    T("Top: gap rows per market. Bottom: verdicts by round", "Вверху: пробелы по рынкам. Внизу: вердикты по раундам"),
                    T("GAPS AND CHECKS", "ПРОБЕЛЫ И ПРОВЕРКИ"), desc)
    banner(c, 106, take)
    c.panel(24, y0, W - 48, gp_h, T("GAP ROWS PER MARKET, BY RESULT", "СТРОКИ ПРОБЕЛОВ ПО РЫНКАМ И РЕЗУЛЬТАТУ"))
    ly = y0 + 54
    for k, col, lab, lx, dy in leg_items:
        hol = k in GAP_HOLLOW
        rect(c, lx, ly + dy - 12, 14, 14, col, 0.0 if hol else 0.95, col if hol else "none", 1.4 if hol else 1, 2)
        put(c, lx + 20, ly + dy, lab, FS_MIN, INK, box=300)
    if others:
        lines_put(c, 42, ly + leg_items[-1][4] + 24, other_txt, W - 84, FS_MIN, MUTED)
    y = y0 + 54 + leg_h
    mx = max(tot.values())
    bx0, bmax = 520, W - 24 - 18 - 520 - 60
    for k, m in enumerate(order):
        if k % 2 == 0:
            rect(c, 30, y - 3, W - 60, RH, INK, 0.035, rx=4)
        put(c, 42, y + 14, short_name(nm(m), FS_MIN, 460), FS_MIN, INK, box=460)
        xx = bx0
        for cl, col in GAP_CLASSES:
            n_ = per[m][cl]
            if n_:
                w_ = n_ / mx * bmax
                hol = cl in GAP_HOLLOW
                rect(c, xx, y + 2, w_, 14, col, 0.0 if hol else 0.95, col if hol else "none", 1.4 if hol else 1, 2)
                xx += w_
        put(c, xx + 8, y + 14, str(tot[m]), FS_MIN, INK, "start", 700, box=60)
        y += RH
    # --- verdict table
    c.panel(24, y1, W - 48, vt_h, T("VERIFICATION LOG: %s VERDICT ROWS, PER ROUND", "ЖУРНАЛ ПРОВЕРКИ: %s СТРОК ВЕРДИКТОВ ПО РАУНДАМ") % fnum(len(VL), lang))
    hy = y1 + 58
    put(c, 42, hy + 18, T("verdict, then what it means", "вердикт и что он значит"), FS_MIN, MUTED, box=LBW)
    for (k, kind), cx in zip(groups, CX):
        put(c, cx, hy, T("round %d", "раунд %d") % k, FS_MIN, MUTED, "middle", box=80)
        put(c, cx, hy + 18, T("figures", "цифры") if kind == "fig" else T("positions", "позиции"), FS_MIN, MUTED, "middle", box=80)
    put(c, TX, hy + 18, T("total", "всего"), FS_MIN, MUTED, "middle", box=60)
    y = hy + 30
    allrows = [(lab, e, pred, col, ind, True) for _, lab, e, pred, col, ind in rows]
    tmax = max([sum(1 for r in VL if pred(r)) for _, _, pred, _, _, _ in allrows] + [sum(1 for r in VL if r["act"] == k) for k, _, _, _ in act_rows])
    def draw_row(y, lab, e, pred, col, ind, bold):
        x0 = 42 + 22 * ind
        if not ind:
            rect(c, x0, y + 4, 12, 12, col, 0.95, "none", 1, 2)
        tcol = TINT_TEXT.get(col, col)
        put(c, x0 + (20 if not ind else 0), y + 15, lab, FS_SMALL if not ind else FS_MIN, INK if not ind else tcol, "start", 700, box=LBW - 20 * (1 - ind) - 22 * ind)
        for gk, cx in zip(groups, CX):
            n_ = cnt(pred, gk)
            put(c, cx, y + 15, str(n_) if n_ else "–", FS_MIN, INK if n_ else MUTED, "middle", 700 if n_ else 400, box=78)
        n_ = sum(1 for r in VL if pred(r))
        put(c, TX, y + 15, str(n_), FS_MIN, tcol, "middle", 800, box=60)
        rect(c, BX0, y + 4, max(n_ / tmax * BW, 2), 12, col, 0.9, "none", 1, 2)
        yy = y + 26
        if e:
            yy = lines_put(c, x0 + 20, yy + 10, e, LBW, FS_MIN, MUTED) - 10
        return yy
    for lab, e, pred, col, ind, _ in allrows:
        y = draw_row(y, lab, e, pred, col, ind, True)
    line(c, 42, y + 8, W - 42, y + 8, LINE, 1, 0.9)
    put(c, 42, y + 32, T("WHAT HAPPENED TO THE ROW", "ЧТО СТАЛО СО СТРОКОЙ"), FS_MIN, TEAL, "start", 800, box=LBW, spacing=0.4)
    y += 40
    for key, lab, e, col in act_rows:
        y = draw_row(y, lab, e, (lambda key: lambda r: r["act"] == key)(key), col, 0, True)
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
                        T("RUB, BY UNIT", "РУБЛИ, ПО ЕДИНИЦАМ"), take, INK, rows, ctx, status)


def fig_outcomes(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    P = lambda title, unit, items: dict(wt=1, title=title, unit=unit, items=items, vmax=vmax_of(items))
    d63, d64, d69 = g("D63"), g("D64"), g("D69")
    zoe = [bar_item(ctx, rid, lang, label=T("Revenue", "Выручка")) for rid in ("R12-025", "R12-024", "R12-023")]
    zoe[2]["note"] = T("Change vs prior year: %s (D63)", "Изменение к прошлому году: %s (D63)") % pct(d63["value"], lang, True)
    r26 = g("R12-026")
    zoe.append(num_item(ctx, "R12-026", lang, label=T("Operating loss", "Операционный убыток"), txt=neg_money(r26, lang), col=BLOCKED))
    zoe.append(fact_item(ctx, "R12-027", lang, 3, pw((1, 1, 1), 0), label=T("Reason stated by ZOE", "Причина по словам ZOE (цитата)")))
    oura = [bar_item(ctx, "R12-015", lang, label=T("Revenue, fiscal 2024", "Выручка, фискальный 2024")),
            bar_item(ctx, "R12-014", lang, label=T("Revenue, fiscal 2025", "Выручка, фискальный 2025")),
            bar_item(ctx, "R12-016", lang, label=T("Revenue, nine months only", "Выручка, только девять месяцев"))]
    oura[1]["note"] = T("Growth fiscal 2025 vs 2024: %s (D64)", "Рост фискального 2025 к 2024: %s (D64)") % pct(d64["value"], lang, True)
    mar = [bar_item(ctx, "R10-053", lang, label=T("Revenue, 2024", "Выручка, 2024")), bar_item(ctx, "R10-052", lang, label=T("Revenue, 2025", "Выручка, 2025"))]
    r54 = g("R10-054")
    mar.append(num_item(ctx, "R10-054", lang, label=T("Operating loss, 2025", "Операционный убыток, 2025"), txt=neg_money(r54, lang), col=BLOCKED))
    mar.append(dict(t="note", s=T("Operating margin 2025: %s (D69)", "Операционная маржа 2025: %s (D69)") % pct(d69["value"], lang), col=BLOCKED, w=700))
    bolt = [num_item(ctx, "R15-020", lang, label=T("Accumulated deficit", "Накопленный дефицит")),
            num_item(ctx, "R15-021", lang, label=T("Cash and equivalents", "Денежные средства")),
            num_item(ctx, "R15-022", lang, label=T("Net loss, six months", "Чистый убыток, шесть месяцев"), col=BLOCKED),
            fact_item(ctx, "R15-023", lang, 3, pw((1, 1, 1), 1), label=T("Mylo leather", "Кожа Mylo (цитата)"))]
    lin = [num_item(ctx, "R12-028", lang, label=T("Group sales, 2025", "Продажи группы, 2025")),
           num_item(ctx, "R12-029", lang, label=T("EBIT, 2025", "EBIT, 2025")),
           num_item(ctx, "R12-030", lang, label=T("Price effect in organic growth", "Ценовой эффект в органическом росте"), txt=pct(g("R12-030")["value"], lang, True)),
           num_item(ctx, "R12-031", lang, label=T("Volume / mix effect", "Эффект объёма и ассортимента"), txt=pct(g("R12-031")["value"], lang, True), col=BLOCKED)]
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
                        T("FROM FILINGS", "ИЗ ОТЧЁТНОСТИ"), take, INK, rows, ctx, status)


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
        vt = r["value_text"].strip()      # the column is "quote in the source language": verbatim, never re-notated (a date stays "18 June 2025")
        x["body"] = wrap(clip_fact(vt, TW, 3), FS_MIN, TW) if vt else []
        x["ent"] = wrap(ent_ru(r["entity"], lang), FS_MIN, TW)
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
    banner(c, 106, take)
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
                rect(c, 20, y - 4, W - 40, x["h"], INK, 0.035, rx=4)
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
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g

    def num(rid, label, txt=None):
        r = g(rid)
        return dict(t="num", label=label, txt=txt or amount(r, lang), col=TEAL, sub=sub_of(r, lang))

    def fact(rid, label):
        r = g(rid)
        return dict(t="fact", label=label, txt=value_text(r, lang), sub=sub_of(r, lang), col=TEAL)
    r37 = g("R29-037")
    call_amts = amounts_in(r37["value_text"], lang)
    n_proj = re.search(r"up to (\w+) projects", r37["value_text"]).group(1)
    per_proj = [cur_amt(float(n.replace(",", "")), c, lang) for c, n in
                re.findall(r"(USD|GBP) ([\d,]+)", r37["scope"].split("per project", 1)[1])]
    if len(call_amts) != 2 or len(per_proj) != 2:
        raise SystemExit("R29-037: call or per-project amounts not found")
    space_fl = dict(t="fact", label=T("Space Florida + UK Space Agency joint call", "Совместный конкурс Space Florida + UK Space Agency"),
                    txt=T("%s + %s in total, up to %s projects; per project up to %s + %s",
                          "%s + %s всего, до %s проектов; на проект до %s + %s") % (
                        call_amts[0], call_amts[1], T(n_proj, {"two": "двух"}.get(n_proj, n_proj)), per_proj[0], per_proj[1]),
                    sub=sub_of(r37, lang), col=TEAL)
    us = [num("R22-122", T("SBIR/STTR Phase I: largest award without an SBA waiver", "SBIR/STTR, фаза I: наибольший грант без разрешения SBA")),
          num("R22-123", T("SBIR/STTR Phase II: largest award without an SBA waiver", "SBIR/STTR, фаза II: наибольший грант без разрешения SBA")),
          space_fl]
    e78, e81, e82 = g("R22-078"), g("R22-081"), g("R22-082")
    r86 = g("R22-086")
    eq = amounts_in(r86["value_text"], lang)
    cut = period(re.sub(r"\s*cut-off$", "", e78["period"]), lang)
    ann = ddate(_dt.date.fromisoformat(e81["source_date"]), lang)
    uk = [num("R29-016", T("SEIS: most a company may raise under the scheme", "SEIS: максимум, который компания может привлечь по схеме")),
          num("R29-018", T("Innovate UK: minimal financial assistance cap, rolling %s financial years", "Innovate UK: потолок малой господдержки за %s скользящих финансовых года") %
              re.search(r"rolling (\d+) financial years", g("R29-018")["unit"]).group(1)),
          num("R22-085", T("EIC Accelerator (UK via Horizon Europe association): grant component, up to", "EIC Accelerator (Великобритания как ассоциированная страна Horizon Europe): грантовая часть, до")),
          dict(t="fact", label=T("EIC Fund equity per company", "Доля от EIC Fund на компанию"),
               txt=T("between %s and %s", "от %s до %s") % tuple(eq), sub=sub_of(r86, lang), col=TEAL),
          dict(t="fact", label=T("EIC Accelerator: applications and selections", "EIC Accelerator: заявки и отбор"),
               txt=T("%s full applications for the %s cut-off (R22-078). %s companies selected in the round announced %s, cut-off not printed (R22-081); they requested %s (R22-082).",
                     "%s полных заявок на срок подачи %s (R22-078). %s компаний отобрано в раунде, объявленном %s, срок подачи не напечатан (R22-081); они запросили %s (R22-082).") % (
                   fnum(e78["value"], lang), cut, fnum(e81["value"], lang), ann, money(e82["value"], e82["unit"], lang)),
               sub="R22-078, R22-081, R22-082 · %s" % sword(e82["status"], lang), col=TEAL),
          dict(t="note", s=T("No success rate is printed in the UK-route rows; the %s and the %s come from different EIC pages and are not divided here.",
                             "В строках британского маршрута доля успеха не напечатана; %s и %s взяты с разных страниц EIC и здесь не делятся.") % (
                             fnum(e78["value"], lang), fnum(e81["value"], lang)), col=MUTED)]
    kz = [num("R29-024", T("QazInnovations innovation grant, stage 2: up to", "QazInnovations, инновационный грант, этап 2: до")),
          num("R29-030", T("Science Fund: largest grant per project", "Научный фонд: наибольший грант на проект")),
          num("R29-032", T("Science Fund: co-financing required from an existing company, at least", "Научный фонд: софинансирование действующей компании, не менее"))]
    # success rates as printed (per cent of applications that got money)
    nih = []
    for rid in ("R22-135", "R22-139", "R22-143", "R22-147", "R22-151"):
        r = g(rid)
        coarse = places(r["value_text"]) <= 2          # the file stores this year's rate as 0.13, not 0.1907...
        nih.append(dict(t="hbar", label=period(r["period"], lang),
                        sub="%s · %s%s" % (rid, sword(r["status"], lang), T(" · whole per cent in the file", " · в файле до целого процента") if coarse else ""),
                        val=float(r["value"]), txt=pct(r["value"], lang)))
    kzs = []
    for rid in ("R29-027", "R29-026", "R29-029", "R29-028"):
        r = g(rid)
        stage = re.search(r"stage (\d)", r["metric"]).group(1)
        kzs.append(dict(t="hbar", label=T("QazInnovations stage %s, %s", "QazInnovations, этап %s, %s") % (stage, period(r["period"], lang)),
                        sub=T("%s of %s · %s · %s", "%s из %s · %s · %s") % tuple(re.match(r"(\d+) of (\d+)", r["value_text"]).groups() + (rid, sword(r["status"], lang))),
                        val=float(r["value"]), txt=pct(r["value"], lang)))
    r19, r17_, r18_ = g("R22-119"), g("R22-117"), g("R22-118")
    kzs.append(dict(t="hbar", label=T("Science Committee grant competitions, %s", "Конкурсы Комитета науки, %s") % re.match(r"(\d{4}-\d{4})", r19["period"]).group(1),
                    sub=T("%s of %s projects · R22-117, R22-118, R22-119 · %s", "%s из %s проектов · R22-117, R22-118, R22-119 · %s") % (
                        fnum(r18_["value"], lang), fnum(r17_["value"], lang), sword(r19["status"], lang)), val=float(r19["value"]), txt=pct(r19["value"], lang)))
    P = lambda title, unit, items, vmax=None: dict(wt=1, title=title, unit=unit, items=items, vmax=vmax or vmax_of(items))
    rows = [[P(T("US entity", "Юрлицо в США"), T("USD (the joint call also in GBP, not converted); ceilings per award or money per call; not budgets",
                                                 "$ (совместный конкурс также в £, без пересчёта); потолок на грант или деньги конкурса; не бюджеты"), us),
             P(T("UK entity", "Юрлицо в Великобритании"), T("GBP and EUR, not converted; caps of different kinds", "£ и €, без пересчёта; потолки разного рода"), uk),
             P(T("Kazakhstan entity", "Юрлицо в Казахстане"), T("KZT, not converted; ceilings per grant; per cent", "тенге, без пересчёта; потолки на грант; проценты"), kz)],
            [P(T("US: NIH research project grants, success rate", "США: исследовательские гранты NIH, доля успеха"),
               T("% of competing applications funded, all NIH (not SBIR only); scale 0-100%", "% профинансированных конкурсных заявок, весь NIH (не только SBIR); шкала 0-100 %"), nih, 100),
             P(T("Kazakhstan: share of applications that got money", "Казахстан: доля заявок, получивших деньги"),
               T("% of applications; QazInnovations shares are our division of the printed counts; stage-2 applicants have passed stage 1; programmes differ (named per bar); one 0-100% scale for reading only",
                 "% заявок; доли QazInnovations - наше деление напечатанных чисел; на этап 2 подают прошедшие этап 1; программы разные (названы у столбцов); одна шкала 0-100 % только для чтения"), kzs, 100)]]
    allrates = nih + kzs
    lo, hi = min(allrates, key=lambda b: b["val"]), max(allrates, key=lambda b: b["val"])
    take = T("Ceilings are printed in three currencies and are not converted: %s per SBIR Phase II award (US), an EIC grant component up to %s (UK route), %s per Science Fund project (Kazakhstan). Success rates, printed or computed from printed counts, run from %s (%s) to %s (%s).",
             "Потолки напечатаны в трёх валютах и не пересчитываются: %s на грант SBIR фазы II (США), грантовая часть EIC до %s (британский маршрут), %s на проект Научного фонда (Казахстан). Доли успеха, напечатанные или рассчитанные по напечатанным числам, - от %s (%s) до %s (%s).") % (
        amount(g("R22-123"), lang), amount(g("R22-085"), lang), amount(g("R29-030"), lang),
        lo["txt"], lo["label"], hi["txt"], hi["label"])
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", [i for i in ctx.ids if FIG_ID.match(i)], lang)
    return figure_frame(lang, T("Funding routes for the three entities", "Маршруты финансирования трёх юрлиц"),
                        T("Own-currency amounts; success rates printed or counted", "Суммы в своей валюте; доля успеха напечатана или исчислена"),
                        T("FUNDING ROUTES", "ФИНАНСИРОВАНИЕ"), take, INK, rows, ctx, status)


# --- 10b. adjacent demand ----------------------------------------------------------------------------
DEMAND = [
    (("Supplements", "БАД"), [("R24-113", "US", "used any dietary supplement in the past 30 days", "принимали любую БАД за последние 30 дней")]),
    (("Health wearables", "Носимые устройства для здоровья"), [
        ("R24-190", "US", "use a wearable device for health management", "используют носимое устройство для здоровья"),
        ("R31-006", "US", "have a smartwatch", "имеют умные часы")]),
    (("Sleep", "Сон"), [
        ("R24-152", "US", "have used a sleep-tracking device", "пользовались устройством для отслеживания сна"),
        ("R24-162", "US", "trouble staying asleep most days or every day", "трудно не просыпаться ночью - большинство дней или каждый день"),
        ("R24-161", "US", "trouble falling asleep most days or every day", "трудно заснуть - большинство дней или каждый день")]),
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
             "Доли тех, кто уже делает, имеет или отмечает смежное, - от %s (%s, %s) до %s (%s, %s). Каждый столбец - свой опрос, страна, год и вопрос; общая у столбцов только ось 0-100 %%, рынка они не составляют.") % (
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
             "Доли осознанных сновидений - средняя метаанализа по опубликованным исследованиям (много выборок студентов), а не опрос населения.")
    nh = block_h(note, W - 48, FS_MIN)
    ch = y_ax + 26 + body + 14 + nh + 12
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", list(ctx.ids), lang)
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
             "Сделки-аналоги в реестре - от %s (%s) до %s (%s), разница %s порядка на логарифмической оси; %d из %d - VERIFIED по отчётности или релизам компаний.") % (
        pts[-1]["txt"], pts[-1]["label"], pts[0]["txt"], pts[0]["label"], fnum(math.log10(pts[0]["m"] / pts[-1]["m"]), lang, 1),
        sum(1 for p in pts if p["st"] == "VERIFIED"), len(pts))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    ytop = y_leg + 30
    body = sum(p["h"] for p in pts)
    nh = block_h(note, W - 48, FS_MIN)
    ch = ytop + body + 56 + nh + 12
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - per deal, the marker shape and the word: ", "Статус - у каждой сделки форма маркера и слово: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Acquisition prices on a log axis: ", "Цены приобретений на логарифмической оси: ") + "; ".join("%s %s (%s, %s)" % (p["label"], p["txt"], p["id"], p["st"]) for p in pts) + ". " + take + " " + note
    c = make_canvas(H, T("Deals and comparables: what buyers paid", "Сделки и аналоги: сколько заплатили"),
                    T("USD, logarithmic axis: each gridline step is a fixed multiple", "Доллары, лог. ось: шаг сетки - постоянный множитель"),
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
            e["dtxt"] = "%d-%d" % (ys[0], ys[1])
        elif kind == "cluster":
            ds = []
            for r in rs:
                d_ = find_dates(re.search(r"closes ([^;.]*)", r["value_text"] + " " + r["metric"]).group(1))
                if len(d_) != 1:
                    raise SystemExit("horizon: a closing date is missing in %s" % r["id"])
                ds.append((d_[0], r["id"]))
            (e["d0"], e["id0"]), (e["d1"], e["id1"]) = min(ds), max(ds)
            e["dtxt"] = "%s - %s" % (ddate(e["d0"], lang), ddate(e["d1"], lang))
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
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Scheduled events: ", "Запланированные события: ") + "; ".join("%s - %s (%s)" % (e["label"], e["dtxt"], e["rs"][0]["id"]) for e in ev) + ". " + take
    c = make_canvas(H, T("Horizon: dated rules and programme deadlines", "Горизонт: даты правил и сроки программ"),
                    T("Dates as printed in the registers; no forecasts", "Даты как напечатаны в реестрах; без прогнозов"),
                    T("HORIZON TO %d" % (a1.year - 1), "ГОРИЗОНТ ДО %d" % (a1.year - 1)), desc)
    banner(c, 106, take)
    x = 24
    for shp, col, hol, lab in (("diamond", TEAL, False, T("dated event", "событие с датой")), ("diamond", AMBER, True, T("proposal", "предложение")),
                               ("diamond", MUTED, True, T("already applies", "уже применяется"))):
        c.add(glyph(shp, x + 8, y_leg - 5, col, 6, hol))
        put(c, x + 24, y_leg, lab, FS_SMALL, INK, box=300)
        x += 24 + text_width(lab, FS_SMALL) + 30
    rect(c, x, y_leg - 12, 36, 10, VIOLET, 0.5, VIOLET, 1, 2)
    put(c, x + 44, y_leg, T("period; arrow = runs past the axis", "период; стрелка - за осью"), FS_SMALL, INK, box=W - 24 - x - 44)
    x += 44 + text_width(T("period; arrow = runs past the axis", "период; стрелка - за осью"), FS_SMALL) + 30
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
                c.add(glyph("diamond", X(e["d0"]), cy, col, 7, hol))
                tx, anc = (X(e["d0"]) + 14, "start") if X(e["d0"]) + 14 + text_width(e["dtxt"], FS_MIN, True) < W - 24 else (X(e["d0"]) - 14, "end")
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

UNIT_LINE = {"usdm": ("USD, fiscal years; axis from 0", "доллары, финансовые годы; ось от 0"),
             "pct": ("per cent; axis from 0", "проценты; ось от 0"), "usd": ("USD, tax years; axis from 0", "доллары, налоговые годы; ось от 0")}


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
    NC, GAPX = 3, 12
    PWD = (W - 48 - GAPX * (NC - 1)) / NC
    inner = PWD - 2 * PAD
    for p in panels:
        p["tl"] = wrap(p["title"], FS_BODY, inner, True)
        p["ul"] = wrap(T(*UNIT_LINE[p["kind"]]) + (("; " + p["note"]) if p["note"] else ""), FS_MIN, inner)
    CH = 150
    rows = [panels[i:i + NC] for i in range(0, len(panels), NC)]
    for p in panels:
        p["il"] = wrap(idspan([r["id"] for r in p["rs"]]), FS_MIN, inner)
    rh = [max(22 * len(p["tl"]) + 19 * len(p["ul"]) + 19 * len(p["il"]) for p in rw) + 30 + CH + 36 for rw in rows]
    def first_last(i):
        p = panels[i]
        return (p["title"], sval(p["vs"][0], p["kind"], lang), p["ys"][0], sval(p["vs"][-1], p["kind"], lang), p["ys"][-1])
    mic, sup, kz = (next(i for i, s in enumerate(SERIES) if s[0].startswith(k)) for k in
                    ("NIH / RCDC category: Microbiome", "NIH / RCDC category: Dietary Supplements", "Bureau of National Statistics KZ"))
    pk = panels[kz]
    kb = pk["ys"].index(pk["brk"])
    kz_txt = T("%s: %s (%d) to %s (%d) with marketplaces counted; %s (%d) was measured without them (%s)",
               "%s: %s (%d) → %s (%d) с учётом маркетплейсов; %s (%d) - без них (%s)") % (
        pk["title"], sval(pk["vs"][kb], "pct", lang), pk["ys"][kb], sval(pk["vs"][-1], "pct", lang), pk["ys"][-1],
        sval(pk["vs"][kb - 1], "pct", lang), pk["ys"][kb - 1], SERIES_BREAK[SERIES[kz][0]])
    take = T("%s: %s (%d) to %s (%d); %s: %s (%d) to %s (%d); %s. Each panel has its own axis and unit.",
             "%s: %s (%d) → %s (%d); %s: %s (%d) → %s (%d); %s. У каждой панели своя ось и единица.") % (
        first_last(mic) + first_last(sup) + (kz_txt,))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 14
    y0 = y_leg + 20
    ch = y0 + sum(h + 12 for h in rh)
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - per point, the marker shape and the word: ", "Статус - у каждой точки форма маркера и слово: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Annual series from round 3, one panel each: ", "Годовые ряды раунда 3, по панели на ряд: ") + "; ".join(
        "%s: %s" % (p["title"], ", ".join("%d %s" % (y, sval(v, p["kind"], lang)) for y, v in zip(p["ys"], p["vs"]))) for p in panels) + ". " + take
    c = make_canvas(H, T("Series with three or more years", "Ряды из трёх и более лет"),
                    T("Small multiples: every panel has its own axis and unit", "Малые панели: у каждой своя ось и единица"),
                    T("SMALL MULTIPLES", "МАЛЫЕ ПАНЕЛИ"), desc)
    banner(c, 106, take)
    status_legend(c, 24, y_leg, [s for s in STATUS_WORD if any(r["status"] == s for p in panels for r in p["rs"])], lang)
    y = y0 + 4
    for rw, h in zip(rows, rh):
        for k, p in enumerate(rw):
            x = 24 + k * (PWD + GAPX)
            c.panel(x, y, PWD, h)
            ty = y + 30
            for s in p["tl"]:
                put(c, x + PAD, ty, s, FS_BODY, INK, "start", 700, box=inner)
                ty += 22
            for s in p["ul"]:
                put(c, x + PAD, ty, s, FS_MIN, MUTED, box=inner)
                ty += 19
            gy1 = y + h - 36 - 19 * len(p["il"])
            gy0 = gy1 - CH
            gx0, gx1 = x + PAD + 100, x + PWD - PAD - 30
            vmax = max(p["vs"])
            step = nice_step(vmax, 3)
            top = math.ceil(vmax / step) * step
            if top < vmax * 1.12:
                top += step
            Y = lambda v: gy1 - v / top * (gy1 - gy0)
            v = 0
            while v <= top + 1e-9:
                line(c, gx0, Y(v), gx1 + 10, Y(v), LINE, 1, 0.9 if v == 0 else 0.45)
                put(c, gx0 - 8, Y(v) + 5, sval(v, p["kind"], lang, True) if v else "0", FS_MIN, MUTED, "end", box=gx0 - 8 - x - 6)
                v += step
            n = len(p["vs"])
            XS = lambda i: gx0 + 10 + i * (gx1 - gx0 - 10) / (n - 1)
            cut = p["ys"].index(p["brk"]) if p.get("brk") in p["ys"] else 0
            for seg in ([range(0, cut), range(cut, n)] if cut else [range(n)]):
                if len(seg) > 1:
                    c.add("<polyline points='%s' fill='none' stroke='%s' stroke-width='2.4' stroke-linejoin='round'/>" % (
                        " ".join("%.1f,%.1f" % (XS(i), Y(p["vs"][i])) for i in seg), TEAL))
            if cut:                     # the definition changes here: a dashed rule, no line across it
                xb = (XS(cut - 1) + XS(cut)) / 2
                line(c, xb, gy0, xb, gy1, PLANNED, 1.4, 0.9, "4 4")
                put(c, xb + 4, gy0 + 4, T("method break", "смена метода"), FS_MIN, PLANNED, "start", 700, box=gx1 + 30 - xb)
            for i, (yy, vv, r) in enumerate(zip(p["ys"], p["vs"], p["rs"])):
                shp, col = stat_style(r["status"])
                c.add(glyph(shp, XS(i), Y(vv), col, 5))
                put(c, XS(i), gy1 + 22, ("'%02d" % (yy % 100)) if n > 5 else str(yy), FS_MIN, MUTED, "middle", box=60)
            imax = max(range(n), key=lambda i: p["vs"][i])
            placed = []  # (x0, x1, ybase) of labels already drawn; first/last first, max only if it fits
            for i in [0, n - 1] + ([imax] if imax not in (0, n - 1) else []):
                s_ = sval(p["vs"][i], p["kind"], lang)
                wl = text_width(s_, FS_MIN, True)
                anc = "start" if i == 0 else "end" if i == n - 1 else "middle"
                xl = XS(i) - 6 if i == 0 else XS(i) + 6 if i == n - 1 else XS(i)
                x0_ = xl if anc == "start" else xl - wl if anc == "end" else xl - wl / 2
                nb = p["vs"][1] if i == 0 else p["vs"][n - 2] if i == n - 1 else p["vs"][i]
                cand = [Y(p["vs"][i]) - 12, Y(p["vs"][i]) + 24]
                if nb > p["vs"][i] * 1.15:  # the line rises away from this end: the label goes under it
                    cand.reverse()
                for yl in cand:
                    if yl > gy1 - 4:
                        continue
                    if all(x0_ > b[1] + 6 or x0_ + wl < b[0] - 6 or abs(yl - b[2]) > 19 for b in placed):
                        put(c, xl, yl, s_, FS_MIN, INK, anc, 700, box=150)
                        placed.append((x0_, x0_ + wl, yl))
                        break
            for j, s_ in enumerate(p["il"]):
                put(c, x + PAD, y + h - 12 - 19 * (len(p["il"]) - 1 - j), s_, FS_MIN, MUTED, box=inner)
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
CHECK_COL = {"contradicted": BLOCKED, "unconfirmed": PLANNED, "consistent": GREEN, "not_comparable": TEAL, "not_checked": PLANNED}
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
             "%d направлений: под «За» процитировано %d строк реестров, под «Против» - %d (по направлениям, суммой). Больше строк у «За» в %d направлениях, у «Против» - в %d, поровну - в %d. Число ссылок не мера силы довода.") % (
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
        c.add(glyph(sh, x + 8, y_leg - 5, col))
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
        ty = y + 20 - 9 * (len(nm) - 1)
        for ln in nm:
            put(c, 24, ty, ln, FS_MIN, INK, box=372)
            ty += 19
        cy = y + RH / 2 - 3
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
    allp = [i for r in rows for i in r["pl"]]
    allg = [i for r in rows for i in r["gp"]]
    oc, gc = Counter(PLY[i]["outcome"] for i in allp), Counter(gap_class(GAP[i]["result"]) for i in allg)
    none_p = sum(1 for r in rows if not r["pl"])
    known = len(allp) - oc["unknown"]
    take = T("%d segments: %d player rows are cited, %d with a known outcome and %d unknown; %d segments cite no player row. The page also cites %d gap rows, %d of them UNKNOWN. Rows, not companies; the cited rows are not a sample of any segment.",
             "%d сегментов: процитировано %d строк игроков, у %d исход известен, у %d неизвестен; в %d сегментах нет ни одной строки игрока. Страница цитирует и %d строк пробелов, из них %d - UNKNOWN. Строки, а не компании; процитированные строки - не выборка сегмента.") % (
        len(rows), len(allp), known, oc["unknown"], none_p, len(allg), gc["UNKNOWN"])
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 16
    legA = [(OUT_COL[o], o in OUT_HOLLOW, "%s: %d" % (term(o, lang), oc[o])) for o in OUTCOME_ORDER if oc[o]]
    legB = [(col, k in GAP_HOLLOW, "%s: %d" % (gap_word(k, lang), gc[k])) for k, col in GAP_CLASSES if gc[k]]
    # measure legends on a throw-away canvas
    probe = Canvas(W, 100, "p", "p")
    yL = legend_block(probe, 24, y_leg + 24, legA, W - 48)
    yL = legend_block(probe, 24, yL + 24, legB, W - 48, "circle")
    y_col = yL + 18
    RH = 44
    for r in rows:
        if len(wrap("%s. %s" % (r["num"], cut_name(r["name"], FS_MIN, 10 ** 4)), FS_MIN, 290)) > 2:
            RH = 62
    y0 = y_col + 28
    ch = y0 + len(rows) * RH + 12
    cap = cap4(ctx, lang, "player rows and gap rows cited in each section of PRODUCT_SEGMENTS.md, by recorded outcome and by gap result",
               "строки игроков и пробелов, процитированные в каждом разделе PRODUCT_SEGMENTS.md, по записанному исходу и по результату пробела",
               lambda i: i in PLY or i in GAP)
    fl = footer_lines(cap, status_counts(ctx, lang, lambda i: i in PLY), lang)
    H = ch + foot_h(fl)
    desc = T("Per product segment: player rows cited by recorded outcome, and gap rows cited by result. ", "По сегментам продуктов: процитированные строки игроков по исходу и строки пробелов по результату. ") + "; ".join(
        "%s: %d player rows, %d gap rows" % (r["name"], len(r["pl"]), len(r["gp"])) if lang == "en" else
        "%s: строк игроков %d, строк пробелов %d" % (r["name"], len(r["pl"]), len(r["gp"])) for r in rows) + ". " + take
    c = make_canvas(H, T("Product segments: recorded outcomes and open gaps", "Сегменты: исходы игроков и пробелы"),
                    T("One mark per register row the page cites in each segment", "Один знак на строку реестра, процитированную в сегменте"),
                    T("SEGMENTS", "СЕГМЕНТЫ"), desc)
    banner(c, 106, take)
    yy = y_leg + 24
    put(c, 24, y_leg + 2, T("Player rows by outcome (square; hollow = unknown)", "Строки игроков по исходу (квадрат; пустой = unknown)"), FS_MIN, MUTED, "start", 700, box=W - 48)
    yy = legend_block(c, 24, y_leg + 24 + 4, legA, W - 48)
    put(c, 24, yy - 2 + 2, T("Gap rows by result (circle)", "Строки пробелов по результату (круг)"), FS_MIN, MUTED, "start", 700, box=W - 48)
    legend_block(c, 24, yy + 24, legB, W - 48, "circle")
    AX, BX, P = 332, 772, 10
    put(c, 24, y_col + 12, T("segment", "сегмент"), FS_MIN, MUTED, box=250)
    put(c, AX - 12, y_col + 12, T("players", "игроки"), FS_MIN, MUTED, "end", box=100)
    put(c, AX, y_col + 12, T("one square per player row", "квадрат = строка игрока"), FS_MIN, MUTED, box=380)
    put(c, BX - 12, y_col + 12, T("gaps", "пробелы"), FS_MIN, MUTED, "end", box=100)
    put(c, BX, y_col + 12, T("one circle per gap row", "круг = строка пробела"), FS_MIN, MUTED, box=380)
    y = y0
    for k, r in enumerate(rows):
        if k % 2 == 0:
            rect(c, 20, y - 3, W - 40, RH, INK, 0.035, rx=4)
        nm = wrap("%s. %s" % (r["num"], cut_name(r["name"], FS_MIN, 10 ** 4)), FS_MIN, 290)
        ty = y + RH / 2 - 3 + 5 - 9.5 * (len(nm) - 1) - 3
        for ln in nm:
            put(c, 24, ty, ln, FS_MIN, INK, box=290)
            ty += 19
        cy = y + RH / 2 - 3
        put(c, AX - 12, cy + 6, str(len(r["pl"])), FS_SMALL, INK if r["pl"] else MUTED, "end", 700, box=60)
        put(c, BX - 12, cy + 6, str(len(r["gp"])), FS_SMALL, INK if r["gp"] else MUTED, "end", 700, box=60)
        if not r["pl"]:
            put(c, AX, cy + 6, T("no player row cited", "строк игроков не процитировано"), FS_MIN, MUTED, box=380)
        for j, i in enumerate(r["pl"]):
            o = PLY[i]["outcome"]
            rect(c, AX + j * P, cy - 5, 8, 10, OUT_COL[o], 0.0 if o in OUT_HOLLOW else 0.95, OUT_COL[o], 1.4, 1)
        for j, i in enumerate(r["gp"]):
            gk = gap_class(GAP[i]["result"])
            c.add(glyph("circle", BX + j * P + 4, cy, dict(GAP_CLASSES)[gk], 4, gk in GAP_HOLLOW))
        y += RH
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
            cnt[NOCLAIM if not res else MIXED if len(res) > 1 else next(iter(res))] += 1
            lead = m.group(2).strip().lower()
            hit = next((k for k in by_len if lead.startswith(vw_en[k].lower())), None)
            opn[OTHER_OPEN if hit is None else hit] += 1
        groups.append(dict(num=num, name=title, n=len(paras), cnt=cnt, opn=opn))
    tot, otot = Counter(), Counter()
    for g_ in groups:
        tot.update(g_["cnt"])
        otot.update(g_["opn"])
    n_all = sum(g_["n"] for g_ in groups)
    order = list(md.CHECK_RESULTS) + [MIXED, NOCLAIM]
    col = dict(CHECK_COL, **{MIXED: TEAL, NOCLAIM: OTHER_COL})
    word = lambda k: {MIXED: T("more than one result", "несколько результатов"), NOCLAIM: T("no repository-claim row", "нет строки заявления репозитория")}.get(k, term(k, lang))
    oorder = list(range(len(vw))) + [OTHER_OPEN]
    ocol = lambda k: MUTED if k == OTHER_OPEN else VERDICT_COL[k]
    oword = lambda k: T("opens otherwise", "иное начало") if k == OTHER_OPEN else vw[k]
    legA = [(col[k], False, "%s: %d" % (word(k), tot[k])) for k in order]
    legB = [(ocol(k), k == OTHER_OPEN, "%s: %d" % (oword(k), otot[k])) for k in oorder]
    take = T("%d assumption paragraphs in %d groups. By check_result of the repository-claim rows they cite: %s; %d cite none. By the verdict word the paragraph opens with: %s. Opening words and check_result are two readings, and neither rates the valuation as a whole.",
             "%d абзацев о допущениях в %d группах. По check_result цитируемых строк заявлений: %s; %d не цитируют ни одной. По слову вердикта в начале абзаца: %s. Начальное слово и check_result - два разных прочтения; ни одно не выносит вердикт по оценке стоимости в целом.") % (
        n_all, len(groups), ", ".join("%s %d" % (word(k), tot[k]) for k in order if tot[k] and k != NOCLAIM), tot[NOCLAIM],
        ", ".join("%s %d" % (oword(k), otot[k]) for k in oorder if otot[k]))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 16
    probe = Canvas(W, 100, "p", "p")
    yL = legend_block(probe, 24, y_leg + 24, legA, W - 48)
    yL = legend_block(probe, 24, yL + 24, legB, W - 48)
    y_col = yL + 6
    RH = 66
    y0 = y_col + 30
    ch = y0 + (len(groups) + 1) * RH + 12
    cap = cap4(ctx, lang, "assumption paragraphs of section 6 of VALUATION_RECONCILIATION.md (paragraphs that name a VAL line), classed by the check_result of the repository-claim rows they cite and by the verdict word they open with",
               "абзацы о допущениях раздела 6 VALUATION_RECONCILIATION.md (абзацы, называющие строку VAL), по check_result цитируемых ими строк заявлений репозитория и по слову вердикта в начале",
               lambda i: i in CLM)
    cap = {k: v.replace("(ids ", "(claim rows ").replace("(id ", "(строки заявлений ") for k, v in cap.items()}
    st = ("Status - the registers' check_result words and the page's verdict words are shown as written; neither is a valuation."
          if lang == "en" else "Статус - слова check_result реестра и слова вердикта страницы даны как написаны; ни те, ни другие не являются оценкой стоимости.")
    fl = footer_lines(cap, st, lang)
    H = ch + foot_h(fl)
    desc = T("Assumption paragraphs by group, by claim-check result and by opening verdict word. ", "Абзацы о допущениях по группам, по результату проверки заявлений и по начальному слову вердикта. ") + "; ".join(
        "%s: %d (%s; %s)" % (g_["name"], g_["n"], ", ".join("%s %d" % (word(k), g_["cnt"][k]) for k in order if g_["cnt"][k]),
                              ", ".join("%s %d" % (oword(k), g_["opn"][k]) for k in oorder if g_["opn"][k])) for g_ in groups) + ". " + take
    c = make_canvas(H, T("Valuation assumptions: check result and verdict word", "Допущения оценки: проверка и слово вердикта"),
                    T("Assumption paragraphs of section 6, two readings of each", "Абзацы о допущениях раздела 6, два прочтения каждого"),
                    T("ASSUMPTIONS", "ДОПУЩЕНИЯ"), desc)
    banner(c, 106, take)
    put(c, 24, y_leg + 2, T("Bar 1 - check_result of the claim rows cited", "Столбик 1 - check_result цитируемых строк заявлений"), FS_MIN, MUTED, "start", 700, box=W - 48)
    yy = legend_block(c, 24, y_leg + 26, legA, W - 48)
    put(c, 24, yy - 2, T("Bar 2 - verdict word the paragraph opens with (page vocabulary)", "Столбик 2 - слово вердикта в начале абзаца (словарь страницы)"), FS_MIN, MUTED, "start", 700, box=W - 48)
    legend_block(c, 24, yy + 22, legB, W - 48)
    BX = 420
    mx = max(g_["n"] for g_ in groups)
    UNIT = 560.0 / mx
    put(c, 24, y_col + 14, T("group (page heading)", "группа (заголовок страницы)"), FS_MIN, MUTED, box=380)
    put(c, BX, y_col + 14, T("paragraphs (bar 1 above, bar 2 below)", "абзацы (сверху столбик 1, снизу столбик 2)"), FS_MIN, MUTED, box=560)
    put(c, W - 40, y_col + 14, T("total", "всего"), FS_MIN, MUTED, "end", box=60)
    y = y0
    allrow = dict(num="", name=T("All of section 6", "Весь раздел 6"), n=n_all, cnt=tot, opn=otot)
    for k, g_ in enumerate(groups + [allrow]):
        last = k == len(groups)
        if k % 2 == 0:
            rect(c, 20, y - 3, W - 40, RH, INK, 0.035, rx=4)
        lab = ("%s %s" % (g_["num"], g_["name"])).strip()
        nm = wrap(lab, FS_SMALL, 380, last)
        if len(nm) > 2:
            raise SystemExit("group name needs more than two lines: %r" % lab)
        ty = y + 28 - 9 * (len(nm) - 1)
        for ln in nm:
            put(c, 24, ty, ln, FS_SMALL, INK, "start", 700 if last else 400, box=380)
            ty += 19
        sc = 560.0 / n_all if last else UNIT
        for yb, keys, cnts, cf, hol in ((y + 2, order, g_["cnt"], lambda q: col[q], False), (y + 32, oorder, g_["opn"], ocol, True)):
            x = BX
            for key in keys:
                n_ = cnts[key]
                if not n_:
                    continue
                w_ = n_ * sc
                bar_hollow = hol and key == OTHER_OPEN
                rect(c, x, yb, w_, 26, cf(key), 0.0 if bar_hollow else 0.9, cf(key) if hol else "none", 1.4, 2)
                if w_ >= 22:
                    put(c, x + w_ / 2, yb + 19, str(n_), FS_SMALL, INK if bar_hollow else BG_LINE, "middle", 800, box=max(w_, 22))
                x += w_
        put(c, W - 40, y + 32, str(g_["n"]), FS_SMALL, INK, "end", 700, box=60)
        y += RH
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
    take = T("%d repository claims: %s. Of the %d claims the repository presents as sourced, %d are consistent, %d unconfirmed and %d contradicted; %d judgement and model claims are not_checked. A check result compares a claim with register rows; it does not rate the project.",
             "%d заявлений репозитория: %s. Из %d заявлений, представленных как подтверждённые источником, consistent - %d, unconfirmed - %d, contradicted - %d; суждения и модельные строки (%d) имеют not_checked. Результат проверки сравнивает заявление со строками реестров и не оценивает проект.") % (
        n, ", ".join("%s %d" % (term(k, lang), colsum[k]) for k in md.CHECK_RESULTS if colsum[k]),
        len([i for i, r in CLM.items() if r["repo_status"] == "presented as sourced"]),
        len(cell[("presented as sourced", "consistent")]), len(cell[("presented as sourced", "unconfirmed")]), len(cell[("presented as sourced", "contradicted")]),
        sum(len(cell[(s, "not_checked")]) for s in stats if s in ("judgement", "model")))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    LW, CW = 280, 172
    cols = list(md.CHECK_RESULTS)
    x0 = 24 + LW
    y_head = 96 + th + 22
    rowh = []
    for s in stats:
        mh = max(len(wrap(", ".join(cell[(s, k)]), FS_SMALL, CW - 16)) for k in cols)
        lh = len(wrap(STATUS_EN.get(s, s) if lang == "en" else STATUS_RU[s], FS_SMALL, LW - 16, True))
        rowh.append(max(52 + 0, 14 + 40 + (mh - 1) * 20 if mh else 52, 14 + 20 * lh) )
    hdr = {k: wrap(term(k, lang), FS_MIN, CW - 30, True) for k in cols}       # a column head may wrap (RU words)
    y0 = y_head + 40 + 18 * (max(len(v) for v in hdr.values()) - 1)
    ch = y0 + sum(rowh) + 12 + 40
    cap = cap4(ctx, lang, "the %d rows of MARKET_REPO_CLAIMS.csv, by repo_status and check_result" % n,
               "%d строк MARKET_REPO_CLAIMS.csv по repo_status и check_result" % n, lambda i: i in CLM)
    fl = footer_lines(cap, ("Status - repo_status and check_result are the registers' own words; a check compares a claim with register rows, it is not a valuation."
                            if lang == "en" else "Статус - repo_status и check_result даны словами реестра; проверка сравнивает заявление со строками реестров, а не оценивает стоимость."), lang)
    H = ch + foot_h(fl)
    desc = T("Repository claims by status in the repository and by check result. ", "Заявления репозитория по статусу в репозитории и по результату проверки. ") + "; ".join(
        "%s: %s" % (s if lang == "en" else STATUS_RU[s], ", ".join("%s %s" % (k, "+".join(cell[(s, k)])) for k in cols if cell[(s, k)])) for s in stats) + ". " + take
    c = make_canvas(H, T("Repository claims: status stated against check result", "Заявления репозитория: статус и проверка"),
                    T("Claim ids by repo_status (rows) and check_result (columns)", "Id заявлений: repo_status (строки), check_result (столбцы)"),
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
                put(c, cx + 14, y + 16, "0", FS_SMALL, MUTED, box=CW - 20)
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
        put(c, x0 + j * 172 + 14, y + 24, str(colsum[k]), FS_KICKER, CHECK_COL[k], "start", 800, box=CW - 20)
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
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + th + 16
    probe = Canvas(W, 100, "p", "p")
    yL = legend_block(probe, 24, y_leg + 24, [(OUT_COL[o], o in OUT_HOLLOW, "%s: %d" % (term(o, lang), allc[o])) for o in OUTCOME_ORDER if allc[o]], W - 48)
    y_col = yL + 6
    RH = 29
    y0 = y_col + 30
    ch = y0 + len(order) * RH + 12
    cap = cap4(ctx, lang, "the outcome column of every row of MARKET_PLAYERS.csv, per market", "столбец outcome каждой строки MARKET_PLAYERS.csv по рынкам",
               lambda i: True)
    cap = {k: v.replace("(ids ", "(player rows ").replace("(id ", "(строки игроков ") for k, v in cap.items()}
    fl = footer_lines(cap, status_counts(ctx, lang), lang)
    H = ch + foot_h(fl)
    desc = T("Player rows per market by recorded outcome, known and unknown. ", "Строки игроков по рынкам: известные и неизвестные исходы. ") + "; ".join(
        "%s: %d of %d known" % (rname(m, lang), kn[m], tot[m]) if lang == "en" else "%s: известно %d из %d" % (rname(m, lang), kn[m], tot[m]) for m in order) + ". " + take
    c = make_canvas(H, T("Recorded outcomes: %d of %d player rows", "Записанные исходы: %d из %d строк игроков") % (allk, alln),
                    T("Player rows per market, known outcome against unknown (rows)", "Строки игроков по рынкам: известный и неизвестный исход"),
                    T("OUTCOME COVERAGE", "ПОКРЫТИЕ ИСХОДАМИ"), desc)
    banner(c, 106, take)
    legend_block(c, 24, y_leg + 24, [(OUT_COL[o], o in OUT_HOLLOW, "%s: %d" % (term(o, lang), allc[o])) for o in OUTCOME_ORDER if allc[o]], W - 48)
    BX = 470
    mxr = max(tot.values())
    UNIT = 560.0 / mxr
    put(c, 24, y_col + 14, T("market (sorted by share of known outcomes)", "рынок (по доле известных исходов)"), FS_MIN, MUTED, box=440)
    put(c, BX, y_col + 14, T("player rows by outcome", "строки игроков по исходу"), FS_MIN, MUTED, box=400)
    put(c, W - 24, y_col + 14, T("known / rows", "известно / строк"), FS_MIN, MUTED, "end", box=170)
    y = y0
    for k, m in enumerate(order):
        if k % 2 == 0:
            rect(c, 20, y - 3, W - 40, RH, INK, 0.035, rx=4)
        put(c, 24, y + 17, short_name(rname(m, lang), FS_SMALL, 430), FS_SMALL, INK, box=430)
        x = BX
        for o in OUTCOME_ORDER:
            n_ = per[m][o]
            if not n_:
                continue
            w_ = n_ * UNIT
            rect(c, x, y + 3, w_, 16, OUT_COL[o], 0.0 if o in OUT_HOLLOW else 0.92, OUT_COL[o], 1.4, 2)
            x += w_
        put(c, W - 24, y + 17, "%d / %d" % (kn[m], tot[m]), FS_SMALL, INK, "end", 700, box=120)
        y += RH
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
