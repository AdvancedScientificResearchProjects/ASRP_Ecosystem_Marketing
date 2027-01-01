"""Phone variants of figures: every figure a page shows has one, pages offer it, and it is drawn for a narrow screen."""
import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402

FOLDERS = ("banner", "diagrams", "infographics", "market")


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


class MobileTest(unittest.TestCase):
    def test_every_figure_has_a_phone_variant_with_png_twin(self):
        pages = [os.path.join(ROOT, "README.md"), os.path.join(ROOT, "README.ru.md")] + glob.glob(os.path.join(ROOT, "docs", "**", "*.md"), recursive=True)
        shown = set()
        for page in pages:
            shown.update(os.path.basename(x) for x in re.findall(r'(?:!\[[^\]]*\]\(|src=")([\w./-]+\.svg)', open(page, encoding="utf-8").read()))
        for folder in FOLDERS:
            for svg in sorted(glob.glob(os.path.join(ROOT, "docs/assets", folder, "*.svg"))):
                name = os.path.basename(svg)
                if "-mobile" in name:
                    self.assertTrue(os.path.exists(svg[:-4] + ".png"), "missing PNG twin for " + name)
                    self.assertTrue(os.path.exists(svg.replace("-mobile", "")), "phone variant without desktop figure: " + name)
                elif name in shown:  # a figure no page shows needs no phone variant
                    twin = mobile_pictures.twin(name)
                    self.assertTrue(os.path.exists(os.path.join(os.path.dirname(svg), twin)), "no phone variant for " + name)

    def test_phone_variants_are_drawn_480_wide_with_readable_text(self):
        for folder in FOLDERS:
            for svg in sorted(glob.glob(os.path.join(ROOT, "docs/assets", folder, "*-mobile.*.svg"))):
                raw = open(svg, encoding="utf-8").read()
                m = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)', raw)
                self.assertTrue(m, "no viewBox: " + svg)
                self.assertLessEqual(float(m.group(1)), 480.5, os.path.basename(svg))
                sizes = [float(x) for x in re.findall(r'font-size\s*[=:]\s*["\']?([0-9.]+)', raw)]
                # 13 units at 480 wide is about 9.7 px in a 358 px column
                self.assertGreaterEqual(min(sizes), 13, os.path.basename(svg) + " has text below 13 units")

    def test_pages_offer_the_phone_variant_and_sources_exist(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_pictures.py"), "--check"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_figures_fill_the_column_and_icons_do_not(self):
        page = os.path.join(ROOT, "docs", "MARKET_ANALYSIS.md")
        s = '<picture><source media="(max-width: 600px)" srcset="a-mobile.svg"><img src="a.svg" width="700" alt="x"></picture>'
        once = mobile_pictures.to_picture(s, page)
        self.assertIn('<img src="a.svg" width="100%" alt="x">', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.hub_problems(), [])

    def test_twin_names(self):
        self.assertEqual(mobile_pictures.twin("a/b/x.en.svg"), "a/b/x-mobile.en.svg")
        self.assertEqual(mobile_pictures.twin("x.svg"), "x-mobile.svg")

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "docs", "MARKET_ANALYSIS.md")
        stem = "market-anchor-figures"
        line = '![a "b" & c](assets/market/%s.en.svg)' % stem
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="assets/market/%s-mobile.en.svg"' % stem, once)
        self.assertIn('alt="a &quot;b&quot; &amp; c"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.to_picture("![x](assets/market/none.en.svg)", page), "![x](assets/market/none.en.svg)")

    def test_figure_descriptions_equal_the_svg_desc(self):
        """Each folded 'Figure description' block on a market page is the desktop SVG's <desc>, verbatim (that is why
        tools/market_audit.py does not re-check its numbers), and each figure with a longer <desc> than its alt has one."""
        pages = [p for p in mobile_pictures.pages() if mobile_pictures.described(p)]
        blocks = missing = 0
        for page in pages:
            text = open(page, encoding="utf-8").read()
            for line in text.split("\n"):
                if not mobile_pictures.FIG_LINE.fullmatch(line):
                    continue
                src, alt = mobile_pictures.figure_of(line)
                if "/links/region-" in src:      # the table right below the picture says every link in words
                    self.assertRegex(text.split(line, 1)[1], r"\A\n\n\| [^\n]+ \| [^\n]+ \|\n\|---\|---\|\n\| \d")
                    continue
                desc = mobile_pictures.svg_desc(os.path.join(os.path.dirname(page), src))
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(m.group(2)), desc, "%s in %s" % (src, page))
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
                else:
                    self.assertFalse(m, "description under %s although the desc is no longer than the alt" % src)
                    missing += 1
        self.assertGreater(blocks, 0)

    def test_descriptions_are_idempotent_and_replace(self):
        page = os.path.join(ROOT, "docs", "MARKET_ANALYSIS.md")
        line = '<picture><source media="(max-width: 600px)" srcset="assets/market/market-anchor-figures-mobile.en.svg"><img src="assets/market/market-anchor-figures.en.svg" alt="x"></picture>'
        once = mobile_pictures.add_descriptions(line + "\n\nnext", page)
        self.assertIn("<summary>Figure description</summary>", once)
        self.assertEqual(mobile_pictures.add_descriptions(once, page), once)
        stale = once.replace("<details><summary>Figure description</summary>\n\n", "<details><summary>Figure description</summary>\n\nOLD ")
        self.assertEqual(mobile_pictures.add_descriptions(stale, page), once)
        # the VALUATION pages are never touched
        self.assertEqual(mobile_pictures.add_descriptions(line, os.path.join(ROOT, "docs", "VALUATION.md")), line)
        self.assertEqual(mobile_pictures.add_descriptions(line, os.path.join(ROOT, "docs", "VALUATION.ru.md")), line)

    def test_icons_without_source_are_not_touched(self):
        icon = '| <picture><img src="docs/assets/icons/research.svg" width="44" alt=""></picture> | **x** |'
        self.assertEqual(mobile_pictures.to_picture(icon, os.path.join(ROOT, "README.md")), icon)


if __name__ == "__main__":
    unittest.main()
