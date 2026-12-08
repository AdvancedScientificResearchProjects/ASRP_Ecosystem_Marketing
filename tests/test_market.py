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

    def test_matrix_one_row_per_market_no_empty_cells_and_committed_as_built(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import market_data as md
        import market_matrix as mm
        rel = "docs/market/data/MARKET_MATRIX.csv"
        before = read(rel)
        r = run("tools/market_matrix.py")
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])
        self.assertEqual(before, read(rel), "MARKET_MATRIX.csv is stale: rebuild with tools/market_matrix.py")
        run("tools/market_matrix.py")
        self.assertEqual(before, read(rel), "MARKET_MATRIX.csv is not deterministic")
        rows = md.load("MARKET_MATRIX.csv")
        reg = [m["market_id"] for m in md.load("MARKET_REGISTRY.csv")]
        self.assertEqual([x["market_id"] for x in rows], reg, "matrix rows must follow the registry one-to-one")
        self.assertEqual(list(rows[0].keys()), list(mm.MATRIX_COLUMNS), "CSV header must equal MATRIX_COLUMNS")
        self.assertEqual(set(mm.MATRIX_COLUMNS), set(mm.MATRIX_COLUMNS_RU), "RU definitions must cover every column")
        for x in rows:
            for c, v in x.items():
                self.assertNotEqual(v.strip(), "", "%s/%s is empty" % (x["market_id"], c))
                if c not in mm.TEXT_OK and c not in ("market_id", "group", "tier", "headline_row", "headline_basis",
                                                     "headline_status", "size_class") and " / " not in v:
                    float(v)  # a count or a percentage
        for lang in ("en", "ru"):
            lines = mm.render(lang, rows)
            table = [ln for ln in lines if ln.startswith("| ")]
            self.assertEqual(len(table), len(reg) + 1, "rendered %s table must have a header and one line per market" % lang)
            self.assertEqual(len({ln.count(" | ") for ln in table}), 1, "rendered %s table has ragged rows" % lang)
            self.assertEqual(mm.render(lang, rows), lines)

    def test_market_pages_have_twins(self):
        d = os.path.join(ROOT, "docs", "market")
        for name in sorted(os.listdir(d)):
            if name.endswith(".md"):
                twin = name[:-6] + ".md" if name.endswith(".ru.md") else name[:-3] + ".ru.md"
                self.assertTrue(os.path.exists(os.path.join(d, twin)), "missing language twin for " + name)
                self.assertIn(twin, read("docs/market/" + name).split("\n")[0], "no language switch on line 1 of " + name)


if __name__ == "__main__":
    unittest.main()
