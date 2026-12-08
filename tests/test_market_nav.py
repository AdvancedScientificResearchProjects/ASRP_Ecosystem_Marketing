"""Navigation of the market-analysis pages: the link checker, the GitHub slug rules and the header / footer function.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import market_nav as nav  # noqa: E402


def write(base, rel, text):
    p = os.path.join(base, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)


class SlugTest(unittest.TestCase):
    def test_github_rules(self):
        self.assertEqual(nav.slug("Agri-holdings: seeds, crop protection"), "agri-holdings-seeds-crop-protection")
        self.assertEqual(nav.slug("What the sources say — sixteen findings"), "what-the-sources-say--sixteen-findings")
        self.assertEqual(nav.slug("1. Online education"), "1-online-education")
        self.assertEqual(nav.slug("Opposing views (a `code` and [link](x.md))"), "opposing-views-a-code-and-link")

    def test_cyrillic(self):
        self.assertEqual(nav.slug("Противоположные точки зрения — позиции"), "противоположные-точки-зрения--позиции")
        self.assertEqual(nav.slug("Выводы для ASRP: суждение, не данные"), "выводы-для-asrp-суждение-не-данные")

    def test_repeated_headings_get_a_suffix_and_fences_are_skipped(self):
        text = "# T\n\n## Gaps\n\n```\n## not a heading\n```\n\n## Gaps\n"
        self.assertEqual([s for _, _, s in nav.headings(text)], ["t", "gaps", "gaps-1"])


class LinkCheckerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = self.tmp.name
        write(self.base, "docs/b.md", "# B\n\n## Раздел один\n\n## Part two\n")
        write(self.base, "docs/img/x.svg", "<svg/>")

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, text):
        write(self.base, "docs/m/a.md", text)
        return nav.check_links(self.base, ["docs/m/a.md"])

    def test_good_links_pass(self):
        text = ("# A\n\n## Own section\n\n[x](../b.md) [y](../b.md#part-two) [z](../b.md#раздел-один) [s](#own-section) "
                "[d](../img/) ![i](../img/x.svg) [web](https://example.com/a#b) [m](mailto:a@b.c)\n")
        self.assertEqual(self.check(text), [])

    def test_missing_file_is_reported(self):
        errs = self.check("# A\n\n[x](../nope.md)\n")
        self.assertEqual(len(errs), 1)
        self.assertIn("does not exist", errs[0])
        self.assertIn("a.md:3", errs[0])

    def test_missing_anchor_is_reported(self):
        errs = self.check("# A\n\n[x](../b.md#part-three) [y](#nothing)\n")
        self.assertEqual(len(errs), 2)
        self.assertTrue(all("anchor not found" in e for e in errs))

    def test_image_target_must_exist(self):
        self.assertEqual(len(self.check("![i](../img/missing.svg)\n")), 1)

    def test_code_comments_and_fences_are_ignored(self):
        self.assertEqual(self.check("# A\n\n`[x](../nope.md)` <!-- [y](../nope.md) -->\n\n```\n[z](../nope.md)\n```\n"), [])

    def test_anchor_check_is_case_insensitive_like_github(self):
        write(self.base, "docs/c.md", "## Part Two\n")
        self.assertEqual(self.check("[x](../c.md#Part-Two)\n"), [])


class HeaderFooterTest(unittest.TestCase):
    def test_header_and_footer_for_a_market_page(self):
        path = "docs/market/markets/probiotics.md"
        prev = ("docs/market/markets/pharma", "Pharma")
        nxt = ("docs/market/markets/neurotech_bci", "Neurotech")
        head = nav.nav_header(path, "T", "Purpose.", [("Figures", "figures")], parent=nav.VERT, prev=prev, nxt=nxt, crumb_name="Probiotics")
        foot = nav.nav_footer(path, nav.VERT, prev, nxt)
        first = head.split("\n")[0]
        self.assertIn("probiotics.ru.md", first)
        self.assertTrue(first.endswith(nav.START) and head.endswith(nav.END))
        self.assertIn("[Target verticals](../VERTICALS.md) · **Probiotics**", head)
        self.assertIn("[← Previous: Pharma](pharma.md) · [All target verticals](../VERTICALS.md) · [Next: Neurotech →](neurotech_bci.md)", head)
        self.assertIn("- [Figures](#figures)", head)
        self.assertTrue(foot.startswith(nav.FSTART) and foot.endswith(nav.FEND))
        for target in ("../../MARKET_ANALYSIS.md", "../MARKET_METHODOLOGY.md", "../DIRECTION_DEBATES.md", "../PRODUCT_SEGMENTS.md",
                       "../VALUATION_RECONCILIATION.md", "../data/README.md", "pharma.md", "neurotech_bci.md"):
            self.assertIn("](%s)" % target, foot)

    def test_russian_header_links_stay_in_russian(self):
        head = nav.nav_header("docs/market/DIRECTION_DEBATES.ru.md", "T", "Цель.", [])
        self.assertIn("[English](DIRECTION_DEBATES.md) | Русский", head)
        self.assertIn("MARKET_ANALYSIS.ru.md", head)

    def test_refresh_changes_only_the_marker_regions(self):
        with tempfile.TemporaryDirectory() as base:
            body = "\nBody line one.\n\n## Section\n\nBody line two.\n"
            write(base, "docs/market/P.md", "**English | [Русский](P.ru.md)**\n\n[← x](y)\n\n<div align=\"center\">\n\n# Title\n\n</div>\n" + body)
            fn = lambda h2s, title: (nav.nav_header("docs/market/P.md", title, "Purpose.", h2s, crumb_name="P"), nav.nav_footer("docs/market/P.md"))
            for _ in range(2):          # the second run must change nothing
                nav.refresh_file(base, "docs/market/P.md", fn)
                text = open(os.path.join(base, "docs/market/P.md"), encoding="utf-8").read()
            self.assertEqual(nav.strip_nav(text).strip("\n"), body.strip("\n"))
            self.assertEqual(text.count(nav.START), 1)
            self.assertEqual(text.count(nav.FSTART), 1)
            self.assertIn("- [Section](#section)", text)


if __name__ == "__main__":
    unittest.main()
