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


class FolderPagesTest(unittest.TestCase):
    def test_landing_pages_list_every_market_and_every_debate_section(self):
        import market_data as md
        reg = md.load("MARKET_REGISTRY.csv")
        eco = [m for m in reg if m["group"] != "vertical"]
        for lang in ("en", "ru"):
            for page in (nav.MAP, nav.MKTS):
                text = open(os.path.join(ROOT, nav.ext(page, lang)), encoding="utf-8").read()
                for m in reg:
                    self.assertIn(m["market_id"] + (".ru.md" if lang == "ru" else ".md"), text, "%s lacks %s" % (page, m["market_id"]))
            text = open(os.path.join(ROOT, nav.ext(nav.MKTS, lang)), encoding="utf-8").read()
            self.assertEqual(text.count("DIRECTION_DEBATES" + (".ru.md#" if lang == "ru" else ".md#")), len(eco))
            for m in eco:     # each ecosystem market page links its own debates section
                page = open(os.path.join(ROOT, nav.ext("docs/market/markets/" + m["market_id"], lang)), encoding="utf-8").read()
                self.assertIn("DIRECTION_DEBATES" + (".ru.md#" if lang == "ru" else ".md#"), page)

    def test_list_of_pages_states_the_number_of_markets(self):
        import market_data as md
        n = len(md.load("MARKET_REGISTRY.csv"))
        for f, word in (("docs/README.md", "%d markets"), ("docs/README.ru.md", "%d рынкам")):
            self.assertIn(word % n, open(os.path.join(ROOT, f), encoding="utf-8").read())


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
        self.assertIn("[Target verticals](../VERTICALS.md) → **Probiotics**", head)
        self.assertIn("[← Previous: Pharma](pharma.md) · [All target verticals](../VERTICALS.md) · [Next: Neurotech →](neurotech_bci.md)", head)
        self.assertIn("- [Figures](#figures)", head)
        self.assertTrue(foot.startswith(nav.FSTART) and foot.endswith(nav.FEND))
        for target in ("../../MARKET_ANALYSIS.md", "../MARKET_METHODOLOGY.md", "../DIRECTION_DEBATES.md", "../PRODUCT_SEGMENTS.md",
                       "../VALUATION_RECONCILIATION.md", "../data/README.md", "../README.md", "pharma.md", "neurotech_bci.md"):
            self.assertIn("](%s)" % target, foot)
        self.assertIn("[↑ Back to top](#)", foot)

    def test_see_also_line_is_printed_when_given(self):
        head = nav.nav_header("docs/market/markets/art_market.md", "T", "Purpose.", [], parent=nav.ECO,
                              see_also="[Direction debates: 9. Art market](../DIRECTION_DEBATES.md#9-art-market)")
        self.assertIn("**See also:** [Direction debates: 9. Art market]", head)

    def test_single_h2_page_lists_its_h3_headings_indented(self):
        self.assertEqual(nav.h2_list("# T\n\n## Only\n\n### A. One\n"), [("Only", "only"), ("A. One", "a-one", 1)])
        head = nav.nav_header("docs/market/P.md", "T", "Purpose.", nav.h2_list("## Only\n\n### A. One\n"))
        self.assertIn("\n  - [A. One](#a-one)", head)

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

    def test_refresh_keeps_the_title_when_the_body_has_a_code_comment(self):
        """A `# comment` in a code block is not a heading: it once replaced the title of the methodology page."""
        with tempfile.TemporaryDirectory() as base:
            body = "\nBody.\n\n## Reproduce\n\n```\n# validate the registers\npython3 tools/market_data.py\n```\n"
            write(base, "docs/market/P.md", "**English | [Русский](P.ru.md)**\n\n[← x](y)\n\n<div align=\"center\">\n\n# Real title\n\n</div>\n" + body)
            fn = lambda h2s, title: (nav.nav_header("docs/market/P.md", title, "Purpose.", h2s, crumb_name="P"), nav.nav_footer("docs/market/P.md"))
            for _ in range(3):          # the fault showed on the second run, when the title sits inside the header region
                nav.refresh_file(base, "docs/market/P.md", fn)
            text = open(os.path.join(base, "docs/market/P.md"), encoding="utf-8").read()
            self.assertEqual([t for lv, t, _ in nav.headings(text) if lv == 1], ["Real title"])
            self.assertEqual(nav.page_title(text), "Real title")

    def test_market_pages_have_a_real_title(self):
        """No page of the market folder is titled by a line of code."""
        import glob
        for f in sorted(glob.glob(os.path.join(ROOT, "docs/market/**/*.md"), recursive=True)):
            text = open(f, encoding="utf-8").read()
            h1 = [t for lv, t, _ in nav.headings(text) if lv == 1]
            self.assertEqual(len(h1), 1, f)
            self.assertNotRegex(h1[0], r"^[a-z]", f)


class EvidenceTest(unittest.TestCase):
    def test_valuation_references_point_to_the_reviewed_edition(self):
        from pathlib import Path
        import re

        base = ("https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/"
                "blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L")
        references = []
        for suffix in (".md", ".ru.md"):
            page = Path(ROOT, "docs/market/VALUATION_RECONCILIATION" + suffix).read_text(encoding="utf-8")
            labels = re.findall(r"\x60VAL:(\d+(?:-\d+)?)\x60", page)
            self.assertEqual(len(labels), 110)
            self.assertIn("147", labels)  # ASRP.art is item 12, not line 12.
            for label in set(labels):
                code = chr(96) + "VAL:" + label + chr(96)
                self.assertEqual(page.count(f"[{code}]({base}{label.replace('-', '-L')})"), labels.count(label))
            references.append(labels)
        self.assertEqual(*references)

    def test_player_groups_retain_every_record_and_source(self):
        import collections
        from pathlib import Path
        import build_market_pages as market

        records = collections.defaultdict(list)
        for row in market.md.load("MARKET_PLAYERS.csv"):
            records[row["market_id"]].append(row)
        for lang in ("ru", "en"):
            for key, rows in records.items():
                page = Path(ROOT, nav.ext("docs/market/markets/" + key, lang)).read_text(encoding="utf-8")
                section = page.split("## " + market.T[lang]["players"] + "\n", 1)[1].split("\n## ", 1)[0]
                for row in rows:
                    self.assertEqual(section.count("- **" + market.cell(row["player"]) + "** · "), 1)
                    token = f'**{row["status"]}** · {row["id"]}<br>'
                    self.assertEqual(section.count(token), 1, row["id"])
                    head, fact = section.split(token)
                    if row["source_url"]:
                        self.assertIn("](" + row["source_url"] + ")", fact.splitlines()[0])
                    if row["outcome"] in ("wound_down", "bankrupt_or_ch11"):
                        self.assertNotIn("действующий игрок" if lang == "ru" else "incumbent", head.splitlines()[-1])


if __name__ == "__main__":
    unittest.main()
