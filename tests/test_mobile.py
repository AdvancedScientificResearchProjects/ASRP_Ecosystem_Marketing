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


if __name__ == "__main__":
    unittest.main()
