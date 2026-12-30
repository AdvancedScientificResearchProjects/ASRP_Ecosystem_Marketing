"""Extract and normalise the numbers in SVG figures (and Markdown pages), language-aware.

Used by tests/test_figure_consistency.py.  Standard library only.

Visible text = the content of <text>/<tspan> elements; <desc>, <title>, <style>, <metadata> are not visible.
Every number becomes a canonical token so that "$106,136" (EN), "$106 136" (RU), "$0.25M" and "$250K",
"0,25 млн" are the same token, and "2026-11-17" and "17.11.2026" are the same date token.
"""
import re
from collections import Counter
from decimal import Decimal

SPACES = "    "
MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11,
    "dec": 12, "янв": 1, "фев": 2, "мар": 3, "апр": 4, "мая": 5, "май": 5, "июн": 6, "июл": 7, "авг": 8, "сен": 9,
    "окт": 10, "ноя": 11, "дек": 12,
}
SCALE = {  # lower-cased suffix -> multiplier
    "k": 10**3, "к": 10**3, "m": 10**6, "b": 10**9, "bn": 10**9, "thousand": 10**3, "million": 10**6, "billion": 10**9,
    "т": 10**3, "тыс": 10**3, "м": 10**6, "млн": 10**6, "млрд": 10**9,
}
_SCALE_RE = "|".join(sorted(SCALE, key=len, reverse=True))
CURRENCY = re.compile(r"[$€£₽¥]|\b[A-Z]{3}\b|тенге|руб")
ID_RE = re.compile(r"\b[RDCSA]\d{1,3}(?:-[A-Z]?\d+)?\b")
WORDLIKE = re.compile(r"\b[A-Za-z]\d[A-Za-z]\b")
ISO_DATE = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")
RU_DATE = re.compile(r"\b(\d{1,2})\.(\d{2})\.(\d{4})\b")


def svg_texts(path, with_desc=False):
    """Visible text lines of an SVG (or, with_desc, the sentences of its <desc>)."""
    import html
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    if with_desc:
        m = re.search(r"<desc[^>]*>(.*?)</desc>", raw, flags=re.S)
        # a description is read sentence by sentence, like the lines of a figure
        return [x for x in re.split(r"(?<=[.;:])\s+", html.unescape(m.group(1))) if x.strip()] if m else []
    raw = re.sub(r"<(desc|title|style|metadata)[^>]*>.*?</\1>", "", raw, flags=re.S)
    return [html.unescape(x) for x in re.findall(r">([^<>]+)<", raw) if x.strip()]


def _canon(d):
    return format(d.normalize(), "f")


QUARTER_RES = (re.compile(r"\b(\d{4})Q([1-4])\b"), re.compile(r"\bQ([1-4])\b"),
               re.compile(r"\b(IV|I{1,3}|[1-4])\s*кв(?:артал\w*|\b\.?)"))
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4}
NUM = re.compile(r"\d{1,3}(?:[ ,]\d{3}(?!\d))+(?:[.,]\d+)?|\d+(?:[.,]\d+)*")


def _value(raw, lang, has_scale):
    """Canonical Decimal for a matched number string, or None when it is a version-like string."""
    if raw.count(".") > 1:
        return None
    thousands_comma = re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", raw)
    if thousands_comma and lang == "ru" and raw.count(",") == 1 and (has_scale or raw.startswith("0,")):
        raw = raw.replace(",", ".")          # Russian decimal comma: "21,622 млрд", "0,125"
    elif thousands_comma:
        raw = raw.replace(",", "")           # "$3,500", "27,283m"
    elif lang == "ru" and "," in raw:
        raw = raw.replace(",", ".")          # "73,9", "46,8"
    return Decimal(raw.replace(" ", "").replace(",", ""))


def tokens(lines, lang, money_only=False):
    """Counter of canonical tokens from text lines in `lang` ('en' or 'ru').  Each line is read on its own."""
    out = Counter()
    # lines are separated by "\n": a number never merges with the next line, but a scale word may start it
    lines = [re.sub(r"[ \t]+", " ", l.translate({ord(c): " " for c in SPACES}).replace("\n", " ")).strip() for l in lines]
    joined = ""
    for i, l in enumerate(lines):
        joined += l + ("\f" if len(l) >= 30 else "\n")   # a long line is a wrapped sentence: its last number may take the next line's unit
    for text in [joined]:

        def take(rx, fn):
            nonlocal text
            def sub(m):
                out[fn(m)] += 1
                return " "
            text = rx.sub(sub, text)

        text = WORDLIKE.sub(" ", text)    # B2B, B2C, P2P: letters around a digit make a name, not a number
        take(ID_RE, lambda m: "id:" + m.group(0))
        take(ISO_DATE, lambda m: "date:%d-%02d-%02d" % (int(m.group(1)), int(m.group(2)), int(m.group(3))))
        take(RU_DATE, lambda m: "date:%d-%02d-%02d" % (int(m.group(3)), int(m.group(2)), int(m.group(1))))
        # quarters become one token each; the year next to them stays a number of its own
        def sub_q(rx, idx):
            nonlocal text
            def f(m):
                g = m.group(idx)
                out["quarter:%d" % (ROMAN.get(g.upper()) or int(g))] += 1
                return (m.group(1) + " ") if idx == 2 and m.re is QUARTER_RES[0] else " "
            text = rx.sub(f, text)
        sub_q(QUARTER_RES[0], 2)
        sub_q(QUARTER_RES[1], 1)
        sub_q(QUARTER_RES[2], 1)

        rx = re.compile(r"(?:(?<!\w)(?P<neg>[-\u2212])[$€£₽]?)?(?<![\d.,])(?P<n>%s)(?![\d])(?:[ \f]?(?P<s>%s)(?![A-Za-zА-Яа-я]))?"
                        % (NUM.pattern, _SCALE_RE), re.I)
        found = []
        for m in rx.finditer(text):
            scale = SCALE.get((m.group("s") or "").lower())
            if scale and m.start("n") and text[m.start("n") - 1].isalpha():
                scale = None   # "B2B": the letter before the number makes the "B" part of a word
            if scale and "\f" in text[m.end("n"):m.start("s")] and len(m.group("n").split(".")[0].split(",")[0]) > 3:
                scale = None   # a year ending a line is not scaled by the first word of the next line
            if scale and len(m.group("s")) == 1 and m.group("s").islower() and m.group("s") != "k" and not CURRENCY.search(
                    text[text.rfind("\n", 0, m.start()) + 1:m.end()]):
                scale = None   # a lone lower-case "m", "t", "т", "м" is a unit (metres, tonnes) unless money is in sight
            d = _value(m.group("n"), lang, scale is not None)
            if d is None:
                out["ver:" + m.group("n")] += 1
                continue
            before = text[:m.start("n")].rstrip(" ~≈")
            money = before.endswith("$") or bool(re.match(r"\s?(\$|долл|USD)", text[m.end():m.end() + 6]))
            found.append([d, scale, bool(m.group("neg")), m.start(), m.end(), money])
        # a range "10-50K": the first number inherits the scale of the second
        for i, f in enumerate(found[:-1]):
            nxt = found[i + 1]
            if (f[1] is None and nxt[1] and f[0] < nxt[0]
                    and text[f[4]:nxt[3]].strip() in ("-", "\u2013", "\u2014", "\u2212")):
                f[1] = nxt[1]
            if (nxt[5] is False and f[5] and text[f[4]:nxt[3]].strip() in ("-", "\u2013", "\u2014", "\u2212")):
                nxt[5] = True      # "$4-6M": the second number is money too
        for d, scale, neg, _, _, money in found:
            if money_only and not money:
                continue
            out[("-" if neg else "") + _canon(d * (scale or 1))] += 1
    return out


def rounding_unit(d):
    """Size of the last written digit of a canonical Decimal: 1730000 -> 10000, 61000 -> 1000, 82050 -> 10."""
    s = format(abs(d), "f")
    if "." in s:
        return Decimal(1).scaleb(-len(s.split(".")[1]))
    return Decimal(1).scaleb(len(s) - len(s.rstrip("0")))


def significant_digits(d):
    return len(format(abs(d), "f").replace(".", "").strip("0"))
