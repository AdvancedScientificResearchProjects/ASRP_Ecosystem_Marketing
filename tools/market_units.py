#!/usr/bin/env python3
"""The unit of a register value, added after `value_text` when the text does not carry it.

A register row has `value_text` (the value as the source printed it: '13', '$17,401', '790.6B') and `unit`
('USD billion', 'USD million', 'JPY billion').  A page that prints '13' alone leaves the reader guessing; this module
returns the words that complete it: '13' -> '13 billion USD', '$17,401' -> '$17,401 million'.

Rule (the same in both languages; Russian gets Russian words):
  * a unit has up to four parts: currency, scale (thousand ... trillion), a noun ('tonnes', '%', 'subscribers') and a
    'per ...' part.  Each part is added only when `value_text` lacks it: any currency sign or name counts as the
    currency, any scale word or abbreviation (million, M, bn, млн, 亿 ...) as the scale, and so on.
  * nothing is added to a value without a digit (a fact in words), nor for units that name no quantity
    ('count', 'text', 'n/a', 'date', 'event', 'ratio', 'class', 'route', 'P value', 'year', ...).
  * the words added never contain a digit, so a page gains no number that is not in the row
    (tools/market_audit.py compares digits).
A unit that cannot be put into Russian is added in English and recorded in UNTRANSLATED.
"""
import re

CURRENCY = {  # code -> Russian name (follows a scale: 'млрд долл. США')
    "USD": "долл. США", "EUR": "евро", "GBP": "фунтов стерлингов", "JPY": "иен", "CNY": "юаней", "RMB": "юаней",
    "CHF": "швейц. франков", "SEK": "шведских крон", "DKK": "датских крон", "RUB": "руб.", "KZT": "тенге", "PHP": "песо",
}
CUR_PRESENT = re.compile(r"[$€£¥₽₸₱]|\b(?:USD|EUR|GBP|JPY|CNY|RMB|CHF|SEK|DKK|RUB|KZT|PHP|US\$|kr|Kr)\b|dollar|euro\b|euros|pound|sterling|"
                         r"rouble|ruble|tenge|yuan|renminbi|\byen\b|franc|krona|kronor|krone|peso|руб|тенге|долл|евро|元|円|亿|万|CHF", re.I)
SCALES = {"thousand": "тыс.", "million": "млн", "billion": "млрд", "trillion": "трлн"}
SCALE_ALIAS = {"k": "thousand", "m": "million", "mn": "million", "bn": "billion", "b": "billion", "tn": "trillion"}
SCALE_PRESENT = re.compile(r"thousand|million|billion|trillion|тыс|млн|млрд|трлн|亿|万|hundred|"
                           r"(?<=\d)\s?(?:[kKmMbBtT]|bn|mn|Tn|tn)\b", re.I)
PER_PRESENT = re.compile(r"/|\bper\b|\ba (?:year|month|week|kg|share|lb|pound|liter|litre)\b|annual|monthly|yearly|weekly|\bp\.a\.", re.I)

# units that name no quantity to print
NO_UNIT = {"", "text", "n/a", "date", "event", "ratio", "class", "route", "P value", "year",
           "currency not in extract", "currency", "index"}

# noun -> (English, Russian, regex that says the text has it already)
_PCT = r"%|percent|per cent|процент"
NOUN = {
    "%": ("%", "%", _PCT), "percent": ("%", "%", _PCT), "% (relative)": ("%", "%", _PCT),
    "% per year": ("% per year", "% в год", r"%.*(?:year|annual|/yr)|(?:year|annual).*%|per cent"),
    "percent of applications": ("% of applications", "% заявок", r"%.*application|percent"),
    "% of GDP": ("% of GDP", "% ВВП", r"%.*GDP|percent"),
    "% change": ("% change", "% изменения", _PCT),
    "percent of qualifying expenditure": ("% of qualifying expenditure", "% квалифицируемых расходов", _PCT),
    "tonnes": ("tonnes", "т", r"tonne|\btons?\b|\bt\b|\bmt\b|\bkt\b|тонн|\bт\b"),
    "tonnes dry weight": ("tonnes dry weight", "т сухого веса", r"tonne|\btons?\b|\bt\b|\bmt\b|тонн|\bт\b"),
    "tonnes meat per tonne caviar": ("tonnes meat per tonne caviar", "т мяса на т икры", r"tonne|\bt\b"),
    "kg": ("kg", "кг", r"\bkg|kilogram|кг"), "kilograms": ("kg", "кг", r"\bkg|kilogram|кг"),
    "kg per person per year": ("kg per person per year", "кг на человека в год", r"\bkg|kilogram|кг"),
    "liters": ("litres", "л", r"lit(?:er|re)|\bl\b|\bл\b"), "litres": ("litres", "л", r"lit(?:er|re)|\bl\b|\bл\b"),
    "pounds": ("pounds", "фунтов", r"pound|£|\blbs?\b"),
    "g per can": ("g per can", "г на банку", r"\bg\b|gram"), "g/kg/day": ("g/kg/day", "г/кг в сутки", r"g/kg|gram"),
    "mmol/L": ("mmol/L", "ммоль/л", r"mmol"),
    "Coursera shares per Udemy share": ("Coursera shares per Udemy share", "акций Coursera за акцию Udemy", r"share"),
    "days": ("days", "дн.", r"\bdays?\b|дн"), "working days": ("working days", "рабочих дней", r"days?|дн"),
    "months": ("months", "мес.", r"month|мес"), "years": ("years", "лет", r"\byears?\b|лет|\byr"),
    "minutes": ("minutes", "мин", r"minute|\bmin\b|мин"), "nights of data": ("nights of data", "ночей данных", r"night"),
    "people": ("people", "чел.", r"people|persons|чел"), "businesses": ("businesses", "предприятий", r"business|firm|compan"),
    "customers": ("customers", "клиентов", r"customer|client"), "buyers": ("buyers", "покупателей", r"buyer|purchaser"),
    "members": ("members", "участников", r"member"), "subscribers": ("subscribers", "подписчиков", r"subscriber"),
    "subscriptions": ("subscriptions", "подписок", r"subscription"), "learners": ("learners", "учащихся", r"learner|student"),
    "units": ("units", "ед.", r"unit"), "downloads": ("downloads", "загрузок", r"download|install"),
    "packs": ("packs", "упаковок", r"pack"), "predictions": ("predictions", "прогнозов", r"prediction|forecast"),
    "US states": ("US states", "штатов США", r"state"), "cent": ("cents", "центов", r"cent|¢"),
}
# the 'per ...' part -> Russian
PER = {
    "kg": "за кг", "pound": "за фунт", "lb": "за фунт", "month": "в месяц", "year": "в год", "week": "в неделю", "share": "за акцию",
    "liter": "за литр", "cm2": "за см²", "kg dry matter": "за кг сухого вещества", "million tokens": "за млн токенов",
    "consumer unit per year": "на единицу потребления в год", "household per week": "на домохозяйство в неделю",
}
UNTRANSLATED = set()   # unit strings that stayed English on Russian pages (filled while pages are built)


def unit_suffix(row, lang):
    """' billion USD' / ' million' / ' %' ... to print after row['value_text']; '' when the text already carries the unit."""
    vt = (row.get("value_text") or "").strip()
    unit = (row.get("unit") or "").strip()
    if not re.search(r"\d", vt) or not unit:
        return ""
    paren = " ".join(re.findall(r"\(([^)]*)\)", unit))
    u = re.sub(r"\s*\([^)]*\)", "", unit).strip()
    if " / " in u:
        u = u.split(" / ")[0].strip()
    if u in NO_UNIT:
        return ""
    ru = lang == "ru"
    per = ""
    head = u
    if u not in NOUN and re.search(r"(?:^|\s)per ", u):
        head, per = [x.strip() for x in re.split(r"(?:^|\s)per ", u, maxsplit=1)]
    toks = head.split()
    cur = next((t for t in toks if t in CURRENCY), "")
    toks = [t for t in toks if t != cur]
    scale = ""
    for t in list(toks):
        s = SCALE_ALIAS.get(t.lower(), t.lower())
        if s in SCALES:
            scale = s
            toks.remove(t)
    if "hundred" in toks:
        return ""                                   # CNY hundred million: the text carries it (亿元)
    if "count" in toks:
        toks.remove("count")
        if not scale:                                 # 'count (million)', 'count (billion)'
            scale = next((w for w in paren.lower().split() if w in SCALES), "")
    noun = " ".join(toks)
    parts = []                                        # (English, Russian) words to add, in reading order
    if scale and not SCALE_PRESENT.search(vt):
        parts.append((scale, SCALES[scale]))
    if cur and not CUR_PRESENT.search(vt):
        parts.append((cur, CURRENCY[cur]))
    if noun:
        if noun in NOUN:
            en, rus, rx = NOUN[noun]
            if not re.search(rx, vt, re.I):
                parts.append((en, rus))
        elif not re.search(r"\b%s" % re.escape(noun.split()[0][:5]), vt, re.I):
            parts.append((noun, noun))
            if ru:
                UNTRANSLATED.add(unit)
    if per:
        first = per.split()[0]
        if not PER_PRESENT.search(vt) and not re.search(r"\b%s\b" % re.escape(first), vt, re.I):
            parts.append(("per " + per, PER.get(per, "per " + per)))
            if ru and per not in PER:
                UNTRANSLATED.add(unit)
    if not parts:
        return ""
    out = " ".join(p[1] if ru else p[0] for p in parts)
    if re.search(r"\d", out):                         # never add a digit
        return ""
    return " " + out
