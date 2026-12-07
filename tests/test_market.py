"""Market-analysis gate: registers validate, derived numbers are computed, pages and figures are built from them.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERATED = ["docs/market/VERTICALS.md", "docs/market/VERTICALS.ru.md", "docs/market/ECOSYSTEM_DIRECTIONS.md",
             "docs/market/ECOSYSTEM_DIRECTIONS.ru.md", "docs/market/CLAIM_CHECKS_AND_SCENARIOS.md",
             "docs/market/CLAIM_CHECKS_AND_SCENARIOS.ru.md", "docs/MARKET_ANALYSIS.md", "docs/MARKET_ANALYSIS.ru.md",
             "docs/market/data/MARKET_DERIVED.csv"]


def run(tool):
    return subprocess.run([sys.executable, tool], cwd=ROOT, capture_output=True, text=True)


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


class MarketTest(unittest.TestCase):
    def test_registers_validate(self):
        r = run("tools/market_data.py")
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_generated_pages_and_derived_rows_are_committed_as_built(self):
        before = {f: read(f) for f in GENERATED}
        for tool in ("tools/market_derive.py", "tools/build_market_pages.py"):
            r = run(tool)
            self.assertEqual(r.returncode, 0, tool + ": " + r.stdout[-2000:] + r.stderr[-2000:])
        for f, old in before.items():
            self.assertEqual(old, read(f), f + " is stale: rebuild with the market tools")

    def test_every_number_maps_to_a_register_row(self):
        r = run("tools/market_audit.py")
        self.assertEqual(r.returncode, 0, r.stdout[-4000:])

    def test_figures_have_language_twins_png_and_metadata(self):
        d = os.path.join(ROOT, "docs", "assets", "market")
        names = set(os.listdir(d))
        svgs = sorted(n for n in names if n.endswith(".svg"))
        self.assertTrue(svgs, "no market figures")
        for n in svgs:
            twin = n.replace(".en.svg", ".ru.svg") if n.endswith(".en.svg") else n.replace(".ru.svg", ".en.svg")
            self.assertIn(twin, names, "missing language twin for " + n)
            self.assertIn(n[:-4] + ".png", names, "missing PNG twin for " + n)
            svg = read("docs/assets/market/" + n)
            for need in ("<title", "<desc", "viewBox", 'role="img"'):
                self.assertIn(need, svg, n + " lacks " + need)

    def test_market_pages_have_twins(self):
        d = os.path.join(ROOT, "docs", "market")
        for name in sorted(os.listdir(d)):
            if name.endswith(".md"):
                twin = name[:-6] + ".md" if name.endswith(".ru.md") else name[:-3] + ".ru.md"
                self.assertTrue(os.path.exists(os.path.join(d, twin)), "missing language twin for " + name)
                self.assertIn(twin, read("docs/market/" + name).split("\n")[0], "no language switch on line 1 of " + name)


if __name__ == "__main__":
    unittest.main()
