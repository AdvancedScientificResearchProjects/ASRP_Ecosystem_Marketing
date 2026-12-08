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
             "docs/market/data/MARKET_DERIVED.csv", "docs/market/data/README.md", "docs/market/data/README.ru.md",
             "docs/market/README.md", "docs/market/README.ru.md", "docs/market/markets/README.md", "docs/market/markets/README.ru.md"]


def run(tool):
    return subprocess.run([sys.executable, tool], cwd=ROOT, capture_output=True, text=True)


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


class MarketTest(unittest.TestCase):
    def test_registers_validate(self):
        r = run("tools/market_data.py")
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_generated_pages_and_derived_rows_are_committed_as_built(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import market_data as md
        pages = ["docs/market/markets/%s%s" % (m["market_id"], x) for m in md.load("MARKET_REGISTRY.csv") for x in (".md", ".ru.md")]
        before = {f: read(f) for f in GENERATED + pages}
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
            self.assertEqual(sum(int(n) for n in x["players_outcome"].split(" / ")), int(x["players"]),
                             "%s: players_outcome must partition the player rows" % x["market_id"])
        # the tag-based columns are counts of the register tags, nothing else
        figs, views = md.load("MARKET_SOURCE_CACHE.csv"), md.load("MARKET_VIEWS.csv")
        for e, col in (("rule", "events_rule"), ("approval", "events_approval"), ("insolvency", "events_insolvency"),
                       ("court_ruling", "events_court")):
            self.assertEqual(sum(int(x[col]) for x in rows), sum(1 for r in figs + views if r["event_type"] == e), col)
        growth = [r for r in figs if r["basis"] == "growth_rate" and (r["value"] or r["value_text"])]
        self.assertEqual(sum(sum(int(n) for n in x["growth_rows_by_level"].split(" / ")) for x in rows), len(growth))
        claims = md.load("MARKET_REPO_CLAIMS.csv")
        listed = {c.split(":")[0] for x in rows if x["claims_check"] != "none" for c in x["claims_check"].split("; ")}
        self.assertEqual(listed, {c["id"] for c in claims if c["market_id"] != "n/a"}, "every claim with a market is listed")
        for lang in ("en", "ru"):
            lines = mm.render(lang, rows)
            table = [ln for ln in lines if ln.startswith("| ")]
            self.assertEqual(len(table), len(reg) + 1, "rendered %s table must have a header and one line per market" % lang)
            self.assertEqual(len({ln.count(" | ") for ln in table}), 1, "rendered %s table has ragged rows" % lang)
            self.assertEqual(mm.render(lang, rows), lines)

    def test_tag_columns_present_and_validated(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import market_data as md
        for name, cols in (("MARKET_SOURCE_CACHE.csv", md.FIG_COLS), ("MARKET_VIEWS.csv", md.VIEW_COLS),
                           ("MARKET_PLAYERS.csv", md.PLAYER_COLS), ("MARKET_REPO_CLAIMS.csv", md.CLAIM_COLS)):
            rows = md.load(name)
            self.assertEqual(list(rows[0].keys()), cols, name + " header must equal the column list in market_data.py")
        for p in md.load("MARKET_PLAYERS.csv"):
            self.assertEqual(p["outcome"] == "unknown", p["outcome_row"] == "", p["id"])

    def test_company_accounts_register(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import market_data as md
        rows = md.accounts()
        self.assertTrue(rows)
        self.assertEqual(list(rows[0].keys()), md.FIG_COLS)
        main = {r["id"] for r in md.load("MARKET_SOURCE_CACHE.csv")}
        ids = [r["id"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(main & set(ids), "ids must be unique across both registers")
        self.assertTrue(all(r["status"] == "VERIFIED" and "data.sec.gov/api/xbrl" in r["source_url"] for r in rows))

    def test_market_pages_have_twins(self):
        d = os.path.join(ROOT, "docs", "market")
        for name in sorted(os.listdir(d)):
            if name.endswith(".md"):
                twin = name[:-6] + ".md" if name.endswith(".ru.md") else name[:-3] + ".ru.md"
                self.assertTrue(os.path.exists(os.path.join(d, twin)), "missing language twin for " + name)
                self.assertIn(twin, read("docs/market/" + name).split("\n")[0], "no language switch on line 1 of " + name)

    def test_unit_is_added_only_where_the_value_text_lacks_it(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import market_units as mu
        row = lambda vt, unit: {"value_text": vt, "unit": unit}
        self.assertEqual(mu.unit_suffix(row("13", "USD billion"), "en"), " billion USD")
        self.assertEqual(mu.unit_suffix(row("13", "USD billion"), "ru"), " млрд долл. США")
        self.assertEqual(mu.unit_suffix(row("$17,401", "USD million"), "en"), " million")
        self.assertEqual(mu.unit_suffix(row("$17.4 billion", "USD billion"), "en"), "")
        self.assertEqual(mu.unit_suffix(row("790.6B", "JPY billion"), "en"), " JPY")
        self.assertEqual(mu.unit_suffix(row("167.29 亿元", "CNY hundred million (= CNY 16.729 billion)"), "en"), "")
        self.assertEqual(mu.unit_suffix(row("2.62", "USD per kg"), "ru"), " долл. США за кг")
        self.assertEqual(mu.unit_suffix(row("46", "count"), "en"), "")
        self.assertEqual(mu.unit_suffix(row("a rule", "text"), "en"), "")

    def test_added_units_bring_no_digit(self):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import market_data as md
        import market_units as mu
        for r in md.load("MARKET_SOURCE_CACHE.csv"):
            for lang in ("en", "ru"):
                self.assertNotRegex(mu.unit_suffix(r, lang), r"\d", r["id"])


if __name__ == "__main__":
    unittest.main()
