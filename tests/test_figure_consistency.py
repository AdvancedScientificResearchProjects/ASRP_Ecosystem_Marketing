"""Figures in two languages must show the same large numbers.

A Russian chart once kept $691,752 where the English chart and the valuation page
said $106,136. Grouped numbers (739,287 / 739 287) are compared between the English
and Russian file of every valuation figure, desktop and phone, and between each
figure's visible text and its own description.
"""
import glob
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "docs", "assets", "infographics")
GROUPED = re.compile(r"(?<![\d.,])[1-9]\d{0,2}(?:[,    ]\d{3})+(?![\d])")


def grouped(text):
    return sorted(re.sub(r"\D", "", m) for m in GROUPED.findall(text))


def visible(svg):
    svg = re.sub(r"<(desc|title)\b.*?</\1>", "", svg, flags=re.S)
    return " | ".join(re.findall(r">([^<>]+)<", svg))


def desc(svg):
    m = re.search(r"<desc\b[^>]*>(.*?)</desc>", svg, flags=re.S)
    return m.group(1) if m else ""


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class FigureNumbers(unittest.TestCase):
    def pairs(self):
        for en in sorted(glob.glob(os.path.join(FIG, "valuation-*.en.svg"))):
            ru = en[:-7] + ".ru.svg"
            if os.path.exists(ru):
                yield en, ru

    def test_valuation_figures_agree_across_languages(self):
        checked = 0
        for en, ru in self.pairs():
            checked += 1
            self.assertEqual(sorted(set(grouped(visible(read(en))))), sorted(set(grouped(visible(read(ru))))),
                             "numbers differ: %s vs %s" % (os.path.basename(en), os.path.basename(ru)))
        self.assertGreaterEqual(checked, 20)

    def test_description_does_not_contradict_the_chart(self):
        # a grouped number in the hidden description must be on the chart itself
        for path in sorted(glob.glob(os.path.join(FIG, "valuation-subsystems.*.svg"))):
            svg = read(path)
            shown = set(grouped(visible(svg)))
            extra = [n for n in set(grouped(desc(svg))) if n not in shown]
            self.assertEqual(extra, [], "%s: in description but not on chart" % os.path.basename(path))


if __name__ == "__main__":
    unittest.main()
