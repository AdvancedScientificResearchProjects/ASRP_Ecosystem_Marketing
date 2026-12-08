"""Figures must show the same numbers in both languages, on desktop and phone, and agree with their page.

A Russian chart once kept $691,752 where the English chart and the valuation page said $106,136, and nothing
caught it.  Four checks now (numbers are normalised by tools/figure_numbers.py: "$106,136", "$106 136",
"0,25 млн $" and "$250K" are the same token; dates, quarters, ids such as R12-025 are tokens of their own):

  A  every <stem>.en.svg / <stem>.ru.svg pair (desktop and -mobile): same numbers in the visible text
  B  every desktop / -mobile pair, per language: same numbers (sets)
  C  dollar amounts >= $1,000 in valuation-*.svg occur on docs/VALUATION.md / .ru.md, or are derived (listed)
  D  numbers >= 1,000 in each <desc> appear in the figure, its language twin or its phone variant

Differences that are explained go into the allow-lists below, each with its reason.  Differences that are real
defects (one language shows a number the other lacks, a chart contradicts its page) go into the dicts named
KNOWN_*: they keep the suite green today, are reported as defects, and the test fails the moment they change
(fixed or different), so they cannot go stale silently.
"""
import glob
import os
import re
import sys
import unittest
from decimal import Decimal
from functools import lru_cache

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import figure_numbers as fn  # noqa: E402

ASSETS = os.path.join(ROOT, "docs", "assets")
PLAIN = re.compile(r"\d+(?:\.\d+)?$")
YEAR = re.compile(r"(19|20)\d\d$")


# ----------------------------------------------------------------------------------------------------------
# helpers (importable: the comparison functions are what the "does it bite" proof calls)
# ----------------------------------------------------------------------------------------------------------
@lru_cache(maxsize=None)
def figure_tokens(path, lang, desc=False, money=False):
    from collections import Counter
    return Counter(fn.tokens(fn.svg_texts(path, with_desc=desc), lang, money_only=money))


def split_years(counter):
    """(counter without plain years, set of years): a year may be repeated by wording, it must not be missing."""
    rest = {k: v for k, v in counter.items() if not YEAR.match(k)}
    return rest, {k for k in counter if YEAR.match(k)}


def diff_counters(a, b):
    """(only_in_a, only_in_b) as dicts token -> count; plain years compare as sets."""
    ra, ya = split_years(a)
    rb, yb = split_years(b)
    da = {k: ra[k] - rb.get(k, 0) for k in ra if ra[k] > rb.get(k, 0)}
    db = {k: rb[k] - ra.get(k, 0) for k in rb if rb[k] > ra.get(k, 0)}
    da.update({k: 1 for k in ya - yb})
    db.update({k: 1 for k in yb - ya})
    return da, db


def language_diff(en_path, ru_path):
    return diff_counters(figure_tokens(en_path, "en"), figure_tokens(ru_path, "ru"))


def variant_diff(desktop_path, phone_path, lang):
    """Token sets, not counts: a phone figure has its own number of gridlines and rows."""
    a, b = set(figure_tokens(desktop_path, lang)), set(figure_tokens(phone_path, lang))
    return a - b, b - a


def rel(path):
    return os.path.relpath(path, ASSETS)


def stem_of(path):
    """'infographics/valuation-funding-mobile' for .../valuation-funding-mobile.en.svg"""
    return re.sub(r"\.(en|ru)\.svg$", "", rel(path))


def all_pairs():
    """[(en_path, ru_path)] for every figure, desktop and phone."""
    out = []
    for en in sorted(glob.glob(os.path.join(ASSETS, "**", "*.en.svg"), recursive=True)):
        ru = en[:-7] + ".ru.svg"
        if os.path.exists(ru):
            out.append((en, ru))
    return out


def variant_pairs(lang):
    out = []
    for ph in sorted(glob.glob(os.path.join(ASSETS, "**", "*-mobile.%s.svg" % lang), recursive=True)):
        dk = ph.replace("-mobile.%s.svg" % lang, ".%s.svg" % lang)
        if os.path.exists(dk):
            out.append((dk, ph))
    return out


def both_sizes(stem, value):
    """One entry for the desktop figure and its phone variant."""
    return {stem: value, stem + "-mobile": value}


# ----------------------------------------------------------------------------------------------------------
# A. language parity
# ----------------------------------------------------------------------------------------------------------
# REAL mismatches: stem -> {"en": tokens only in EN (token: count), "ru": tokens only in RU, "why": ...}.
# Tokens are canonical numbers (scale words applied: 300000 = $300K = "300 т"), "4" = "4.0" etc.
KNOWN_MISMATCHES = {}
KNOWN_MISMATCHES.update(both_sizes("infographics/valuation-funding", {
    "en": {"300000": 1},
    "ru": {"500000": 2, "50000": 1, "300500": 1, "200000": 1, "10000": 1, "5000": 1},
    # tools/valuation_visuals.py ~1415-1456 (VAL_FUNDING rows, "p ..% · envelope" labels).  EN prints the envelope
    # ceiling ("≤$5M", "≤$300K"); RU prints ranges with a floor ("$0,5–5 м", "$50–300 т", "$0,2–1 м", "$10–100 т",
    # "$5–75 т"), so the floors 500K (Templeton, DARPA), 200K (NSF), 50K (agri), 10K (Tesla), 5K (Time Travel) are
    # RU-only.  The NCI SBIR row is $300K in EN but "$300,5 т" = $300,500 in RU (the NCI ask is $300,500 in
    # valuation_data.py:56).  EN rounds, RU is exact; one of the two should change.
    "why": "envelope labels differ: EN ceilings only, RU ranges with floors; NCI $300K (EN) vs $300,500 (RU)",
}))
KNOWN_MISMATCHES.update(both_sizes("infographics/valuation-subsystems", {
    "en": {"739287": 1}, "ru": {},
    # tools/valuation_visuals.py:423 EN "foot" = "Bars to scale against the largest bar (AION $739,287). Measured =
    # tools/ecosystem_valuation.py, cost approach. Nothing realized; not a public offer."  RU foot (~line 475) is
    # shorter: "Масштаб к наибольшей полосе. Измерено = tools/ecosystem_valuation.py. Потенциал; не офферта." -
    # the largest-bar value $739,287 is not stated.
    "why": "RU footer drops 'AION $739,287' (largest bar) and 'cost approach'",
}))
KNOWN_MISMATCHES.update(both_sizes("infographics/maturity-map", {
    "en": {"4": 1}, "ru": {},
    # tools/build_visuals.py:127 EN row ("Agricultural", "public · field trials (Day 4+)"); :156 RU row
    # ("Агроисследование", "публичный · полевые") - the "(Day 4+)" qualifier is missing in RU.
    "why": "RU Agricultural row lacks the '(Day 4+)' qualifier",
}))
KNOWN_MISMATCHES.update(both_sizes("diagrams/03-accreditations-timeline", {
    "en": {"4": 1}, "ru": {},
    # EN event label "AstanaHub · Industry 4.0 Pitch" (visible '4.0 Pitch'), RU label "AstanaHub · Pitch GFS":
    # the RU event name has no "Industry 4.0".  Generator: tools/diagrams_timelines.py (events row).
    "why": "event named 'Industry 4.0 Pitch' in EN, 'Pitch GFS' in RU",
}))
KNOWN_MISMATCHES["market/market-target-companies-2"] = {
    "en": {"180000": 1}, "ru": {},
    # Register row R13-P03 (Earthrise Nutritionals): EN desktop shows "grows spirulina outdoors in California on
    # 180,000 square metres", RU desktop clips that fact to "Дочерняя компания DIC в полной собственности …" so
    # "180 000 кв. м" is missing; RU phone shows it.  Generator: tools/gen_market_figures.py (fact clipping to 3 lines).
    "why": "RU desktop clips the 180,000 m2 fact of R13-P03 (RU phone shows it)",
}
KNOWN_MISMATCHES["market/market-time-series"] = {
    "en": {"1130000000": 1}, "ru": {},
    # NIH microbiome panel (R23-026..030): EN desktop labels the peak "$1.13 B" besides the first and last values;
    # RU desktop omits the peak label (tools/gen_market_figures.py ~4058: "first/last first, max only if it fits"; the
    # RU label is wider).  Phones show it in both languages.
    "why": "RU desktop omits the $1.13 B peak label of the NIH microbiome panel (RU phone shows it)",
}

# Explained differences that are notation or layout, not content.  Same shape as KNOWN_MISMATCHES.
ALLOWED_LANGUAGE_DIFFS = {}
ALLOWED_LANGUAGE_DIFFS.update(both_sizes("market/market-company-outcomes", {
    "en": {}, "ru": {"6": 1},
    # R15-022 row: EN "six months ended 2025-06-30" is spelled out, RU "6 мес. по 2025-06-30" is a numeral.
    "why": "a number written as a word in EN and as a numeral in RU",
}))
ALLOWED_LANGUAGE_DIFFS["market/market-deals"] = {
    "en": {"2000000000": 1}, "ru": {},
    # Log-axis tick "$2 B": tools/gen_market_figures.py:3687-3694 draws every 1/2/5 gridline but labels a tick only
    # when the label fits next to the labels already placed; the RU label "2 млрд $" is wider, so the 2B gridline is
    # unlabelled in RU.  The gridline and every data value are the same in both languages.
    "why": "axis tick label dropped for width in RU (gridline still drawn)",
}


def declared(table, stem):
    entry = table.get(stem)
    return (entry["en"], entry["ru"]) if entry else ({}, {})


class LanguageParity(unittest.TestCase):
    def test_every_figure_has_the_same_numbers_in_both_languages(self):
        pairs = all_pairs()
        self.assertGreaterEqual(len(pairs), 100)
        self.assertGreaterEqual(sum(1 for en, _ in pairs if os.path.basename(en).startswith("valuation-")), 20)
        problems = []
        for en, ru in pairs:
            stem = stem_of(en)
            got = language_diff(en, ru)
            want_known = declared(KNOWN_MISMATCHES, stem)
            want_allowed = declared(ALLOWED_LANGUAGE_DIFFS, stem)
            want = ({**want_known[0], **want_allowed[0]}, {**want_known[1], **want_allowed[1]})
            if got != want:
                problems.append("%s: EN-only %s RU-only %s (declared EN-only %s RU-only %s)"
                                % (stem, got[0], got[1], want[0], want[1]))
        self.assertEqual(problems, [], "numbers differ between the English and Russian figure:\n  " + "\n  ".join(problems))

    def test_allow_lists_name_existing_figures(self):
        stems = {stem_of(en) for en, _ in all_pairs()}
        for table in (KNOWN_MISMATCHES, ALLOWED_LANGUAGE_DIFFS):
            for stem in table:
                self.assertIn(stem, stems)
                self.assertTrue(table[stem]["why"])


# ----------------------------------------------------------------------------------------------------------
# B. desktop vs phone
# ----------------------------------------------------------------------------------------------------------
# stem (desktop name) -> lang -> {"desktop": tokens only on desktop, "phone": tokens only on the phone variant, why}
ALLOWED_VARIANT_DIFFS = {
    "infographics/valuation-bridge": {
        "both": {"desktop": {"4", "6"}, "phone": {"4000000", "6000000"},
                 "why": "desktop label '$4–6 · $10–22M' shares one 'M' between two ranges; phone writes '$4–6M' "
                        "(EN) / '$4–6 млн' (RU) - the same $4M-$6M (tools/valuation_visuals.py:1178 and 1203)"}},
    "market/market-cocoa-price": {
        "both": {"desktop": set(), "phone": {"1", "3"},
                 "why": "phone numbers its four highlighted points 1-4 and lists them below the chart "
                        "(Aug 2023 $3.46/kg ... Mar 2026 $3.24/kg); '2' and '4' also exist as axis ticks"}},
    "market/market-lucid-dream-research": {
        "both": {"desktop": {"10", "20", "30"}, "phone": set(),
                 "why": "desktop has a y-axis with gridlines 0/10/20/30; the phone prints every year's count "
                        "as a row instead and has no axis"}},
    "market/market-outcome-coverage": {
        "both": {"desktop": set(), "phone": {"3", "21", "27"},
                 "why": "phone prints cell counts and totals as numbers; the desktop heat map encodes them by "
                        "colour only (its text holds no standalone numeral)"}},
    "market/market-deals": {
        "en": {"desktop": {"2000000000"}, "phone": set(),
               "why": "desktop log axis labels a '$2 B' tick, the phone axis labels only 100M/1B/5B; the RU "
                      "desktop lacks that label too (see ALLOWED_LANGUAGE_DIFFS)"}},
    "market/market-target-companies-2": {
        "ru": {"desktop": set(), "phone": {"180000"},
               "why": "phone shows the full R13-P03 fact (180 000 m2) that RU desktop clips with '…'; this is the "
                      "same defect as in KNOWN_MISMATCHES"}},
    "market/market-time-series": {
        "ru": {"desktop": set(), "phone": {"1130000000"},
               "why": "phone shows the $1.13 B peak label that RU desktop drops; same defect as in KNOWN_MISMATCHES"}},
}


class DesktopPhoneParity(unittest.TestCase):
    def test_phone_variant_shows_the_same_numbers_as_desktop(self):
        problems = []
        checked = 0
        for lang in ("en", "ru"):
            for dk, ph in variant_pairs(lang):
                checked += 1
                stem = stem_of(dk)
                a, b = variant_diff(dk, ph, lang)
                allow = ALLOWED_VARIANT_DIFFS.get(stem, {})
                entry = allow.get(lang) or allow.get("both") or {"desktop": set(), "phone": set()}
                if (a, b) != (entry["desktop"], entry["phone"]):
                    problems.append("%s.%s: desktop-only %s phone-only %s (declared %s / %s)"
                                    % (stem, lang, sorted(a), sorted(b), sorted(entry["desktop"]), sorted(entry["phone"])))
        self.assertGreaterEqual(checked, 120)
        self.assertEqual(problems, [], "desktop and phone differ:\n  " + "\n  ".join(problems))


# ----------------------------------------------------------------------------------------------------------
# C. valuation figures vs docs/VALUATION*.md
# ----------------------------------------------------------------------------------------------------------
def page_money(lang):
    path = os.path.join(ROOT, "docs", "VALUATION.md" if lang == "en" else "VALUATION.ru.md")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"\]\([^)]*\)", "]", text)            # link targets are not text
    text = re.sub(r"[*`_|]", " ", text)
    return set(k for k in fn.tokens(text.split("\n"), lang, money_only=True) if PLAIN.match(k))


# Amounts a figure computes or rounds itself.  stem -> {value: arithmetic from numbers printed on the page}.
VALUATION_DERIVED = {}
VALUATION_DERIVED.update(both_sizes("infographics/valuation-bridge", {
    65000: "IP portfolio at cost $30-100K (page row 7): mid = 65,000",
    82000: "$0.082M = 0.5 x $164.1K patron traction (page: 'counted at 0.5-1x') = 82,050",
    140000: "$0.14M = web disclosed $140,713 (page)",
}))
VALUATION_DERIVED.update(both_sizes("infographics/valuation-funding", {
    6300000: "$6.3M = '$6,297,500 asked' (page, 12 submitted)",
}))
VALUATION_DERIVED.update(both_sizes("infographics/valuation-lenses", {
    54000: "$54K = DAAT $44,496 + agri $7,216 + emitter archives $2,262 = 53,974 (page row 10)",
    61000: "$61K = conservative store year-1 $61,440 (page)",
    140000: "$0.14M = web disclosed $140,713 (page)",
    191000: "$191K = base store year-1 $190,800 (page)",
    595000: "$595K = upside store year-1 $595,200 (page)",
}))
VALUATION_DERIVED.update(both_sizes("infographics/valuation-map", {
    165000: "'≈$165K cumulative ($164.1K ...' - rounded patron total, the page has $164.1K",
    245000: "P10 $245K = $244,937 (page row 2)",
    714000: "P90 $714K = $713,906 (page row 2)",
}))
VALUATION_DERIVED.update(both_sizes("infographics/valuation-store", {
    61400: "$61.4K = conservative year-1 $61,440 (page)",
}))
VALUATION_DERIVED.update(both_sizes("infographics/valuation-subsystems", {
    22388: "web content = $2,312 + $5,022 + $11,410 + $3,644 (asrp.tech, asrp.science, asrp.media, arcanum12th; page)",
    65000: "IP portfolio mid of at-cost $30-100K (page row 7)",
    82050: "patron traction 0.5 x $164.1K = 82,050 (page row 9)",
}))

# REAL: amounts on a figure that are neither on the page nor derivable from it.  stem -> {value: what is wrong}.
KNOWN_FIGURE_VS_PAGE = {}
KNOWN_FIGURE_VS_PAGE.update(both_sizes("infographics/valuation-bridge", {
    1730000: "'Repos measured $1.73M' (= 1,727,606 in the figure description); page and docs/valuation/data/"
             "capitalization.json say repositories measured $1,810,908 ($1.81M)",
    1870000: "'Grand measured $1.87M' (= 1,868,319); page says $1.86M in one table and $1.95M ($1,951,621) elsewhere",
    2140000: "'As-is floor ≈$2.14M' (= 2,140,369); capitalization.json bridge gives 2,223,671 (+83,302, the same "
             "gap as the repos step)",
}))
KNOWN_FIGURE_VS_PAGE.update(both_sizes("infographics/valuation-dashboard", {
    2320000: "'core P50 + $2.32M measured repos': page has no $2.32M (nearest: core $1,282,595 + $1,032,193 "
             "measured this run = $2.31M)",
    2400000: "'human-team $2.40M': page and capitalization.json say human-team nominal $2.62M ($2,616,497)",
}))
KNOWN_FIGURE_VS_PAGE.update(both_sizes("infographics/valuation-lenses", {
    1730000: "'repos $1.73M': page says $1,810,908 (see valuation-bridge)",
    1870000: "'Grand measured $1.87M': page says $1.86M / $1.95M (see valuation-bridge)",
    2400000: "'Human-team nominal $2.40M': page says $2.62M",
}))
KNOWN_FIGURE_VS_PAGE.update(both_sizes("infographics/valuation-scenarios", {
    800000: "Conservative bar '$0.8-1.5M': page says $1.5-2.2M (the dashboard chart says $1.2-2M, "
            "tools/valuation_visuals.py:541 vs CONSERV at :74)",
    3000000: "Base bar '$3-5M': page, dashboard and lenses say $4-6M (tools/valuation_visuals.py:542 vs BASE at :75)",
}))
KNOWN_FIGURE_VS_PAGE.update(both_sizes("infographics/valuation-subsystems", {
    37510: "'9 smaller repos $37,510': not on the page; the nine repos named there (media 2,314, agri 7,216, "
           "emitter 2,262, generator 0, UOS 555, legal 2,543, Time Machine 0 = 14,890, plus DD repo 81,836 in "
           "ecosystem_valuation.json) do not add up to it",
}))


class ValuationVsPage(unittest.TestCase):
    def test_every_dollar_amount_is_on_the_page_or_accounted_for(self):
        problems = []
        seen = {}
        for lang in ("en", "ru"):
            page = page_money(lang)
            self.assertGreater(len(page), 100, "the page parsed to too few amounts")
            files = sorted(glob.glob(os.path.join(ASSETS, "infographics", "valuation-*.%s.svg" % lang)))
            self.assertGreaterEqual(len(files), 20)
            for f in files:
                stem = stem_of(f)
                for k in figure_tokens(f, lang, money=True):
                    if not PLAIN.match(k) or Decimal(k) < 1000 or k in page:
                        continue
                    v = int(Decimal(k))
                    if v in VALUATION_DERIVED.get(stem, {}):
                        seen[(stem, v, "derived")] = True
                    elif v in KNOWN_FIGURE_VS_PAGE.get(stem, {}):
                        seen[(stem, v, "known")] = True
                    else:
                        problems.append("%s: $%s is neither on %s nor listed as derived" % (os.path.basename(f), k, "the page"))
        self.assertEqual(problems, [], "\n  " + "\n  ".join(problems))
        for table, kind in ((VALUATION_DERIVED, "derived"), (KNOWN_FIGURE_VS_PAGE, "known")):
            for stem, vals in table.items():
                for v in vals:
                    self.assertIn((stem, v, kind), seen, "%s: $%d is listed but no longer needs it - remove" % (stem, v))


# ----------------------------------------------------------------------------------------------------------
# D. description vs chart
# ----------------------------------------------------------------------------------------------------------
# Numbers >= 1,000 that a <desc> carries and no visible text of the figure (or its language twin, or its phone/
# desktop variant) shows, even rounded.  stem (desktop name) -> {"values": set or "*", "why": ...}.
DESC_ONLY = {
    "infographics/valuation-banchenko": {
        "values": {400000000000, 600000000000},
        "why": "desc cites the external context '$400-600B global sleep economy' that the chart omits"},
    "infographics/valuation-bridge": {
        "values": {1933319},
        "why": "desc spells out the intermediate step 1,868,319 + 65,000 = 1,933,319 (the chart shows the steps, "
               "not that sub-total)"},
    "infographics/valuation-dashboard": {
        "values": {118000, 250000, 425308, 739287, 50000},
        "why": "desc lists the core's parts (AION 739,287 + Agents Hierarchy 425,308 + other 118,000 = 1,282,595) and "
               "the crowdfunding strip '50-250 thousand', which the chart does not print"},
    "infographics/valuation-funding": {
        "values": {1500, 2750, 1999000},
        "why": "chart merges Time Travel $2,750 + Temporal Sciences $1,500 into one $4,250 row; "
               "'DARPA 3 x $1,999,000' appears only in the desc"},
    "infographics/valuation-scenarios": {
        "values": {111000, 850000, 1000000, 1050000, 1300000, 10000000000},
        "why": "desc narrates the ladder (cure title +~$111K -> AION ~$850K; pilot ~$1.05M; seed ~$1.30M; IP up to "
               "$1M+; $10B frontier payoff) that the chart shows only as core totals"},
    "infographics/valuation-store": {
        "values": {4800, 18000, 19440, 20000, 42000, 60000, 240000, 259200, 336000},
        "why": "desc gives the arithmetic inputs (bars x EUR 50 x 1.08, units x $3,500) the chart shows as results"},
    "market/market-nft-volume": {
        "values": "*",
        "why": "desc lists every yearly volume of the CryptoSlam and DappRadar series; the chart labels only some"},
    "market/market-time-series": {
        "values": "*",
        "why": "desc lists every yearly point of each panel; the chart labels first, last and peak values only"},
}
# REAL: the description says something the chart contradicts.
KNOWN_DESC_CONTRADICTIONS = {
    "infographics/valuation-dashboard": {
        "values": {800000, 1500000, 3000000},
        "why": "desc (EN and RU) gives 'conservative 0.8 to 1.5 million, base 3 to 5 million', while the dashboard "
               "chart itself shows '$1.2-2M' and '$4-6M' (CONSERV/BASE, tools/valuation_visuals.py:74-75) and the "
               "page says $1.5-2.2M / $4-6M"},
}


def twin_tokens(path, lang):
    """Visible tokens of the figure, its other-language twin and its desktop/phone variant."""
    from collections import Counter
    base = re.sub(r"\.(en|ru)\.svg$", "", path)
    other = "ru" if lang == "en" else "en"
    variant = base[:-len("-mobile")] if base.endswith("-mobile") else base + "-mobile"
    pool = Counter(figure_tokens(path, lang))
    for p, lg in ((base + ".%s.svg" % other, other), (variant + ".%s.svg" % lang, lang), (variant + ".%s.svg" % other, other)):
        if os.path.exists(p):
            pool.update(figure_tokens(p, lg))
    return pool


def desc_only_values(path, lang):
    """Numbers >= 1,000 (not plain years) in the description that no visible text confirms, even rounded."""
    pool = twin_tokens(path, lang)
    plain = [Decimal(k) for k in pool if PLAIN.match(k)]
    out = set()
    for k in figure_tokens(path, lang, desc=True):
        if not PLAIN.match(k) or Decimal(k) < 1000 or YEAR.match(k) or k in pool:
            continue
        n = Decimal(k)
        if any(abs(x - n) <= fn.rounding_unit(x) / 2 and fn.significant_digits(x) >= 2 for x in plain):
            continue        # the chart shows it rounded: 1,727,606 -> $1.73M
        out.add(int(n))
    return out


class DescriptionVsChart(unittest.TestCase):
    def test_description_numbers_are_on_the_chart_or_listed(self):
        problems = []
        used = {}
        for path in sorted(glob.glob(os.path.join(ASSETS, "**", "*.svg"), recursive=True)):
            m = re.search(r"\.(en|ru)\.svg$", path)
            if not m:
                continue
            stem = stem_of(path)
            desk = stem[:-len("-mobile")] if stem.endswith("-mobile") else stem
            for v in desc_only_values(path, m.group(1)):
                if DESC_ONLY.get(desk, {}).get("values") == "*" or v in DESC_ONLY.get(desk, {}).get("values", ()):
                    used[(desk, v, "only")] = True
                elif v in KNOWN_DESC_CONTRADICTIONS.get(desk, {}).get("values", ()):
                    used[(desk, v, "contra")] = True
                else:
                    problems.append("%s: %d is in the description but not on the chart" % (os.path.basename(path), v))
        self.assertEqual(problems, [], "\n  " + "\n  ".join(problems))
        for table, kind in ((DESC_ONLY, "only"), (KNOWN_DESC_CONTRADICTIONS, "contra")):
            for desk, entry in table.items():
                self.assertTrue(entry["why"])
                if entry["values"] == "*":
                    continue
                for v in entry["values"]:
                    self.assertIn((desk, v, kind), used, "%s: %d is listed but no longer needed - remove" % (desk, v))


if __name__ == "__main__":
    unittest.main()
