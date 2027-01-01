"""Regression gate: the repackaged pages must keep every element of the archived README.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


sys.path.insert(0, os.path.join(ROOT, "tools"))
import verify_no_loss  # noqa: E402


class NoLossTest(unittest.TestCase):
    def test_a_deleted_caution_or_figure_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "tools"))
            os.makedirs(os.path.join(tmp, "archive"))
            shutil.copy(os.path.join(ROOT, "tools", "must_keep.json"), os.path.join(tmp, "tools"))
            for _, a in verify_no_loss.PRE_HUB:
                shutil.copy(os.path.join(ROOT, a), os.path.join(tmp, a))
            for f in verify_no_loss.new_files(ROOT):
                os.makedirs(os.path.dirname(os.path.join(tmp, f)), exist_ok=True)
                shutil.copy(os.path.join(ROOT, f), os.path.join(tmp, f))
            self.assertEqual([x for v in verify_no_loss.kept(tmp).values() for x in v], [])
            for lang, page, caution in (("en", "docs/AT_A_GLANCE.md", "none is a partnership or a contract"),
                                        ("ru", "docs/AT_A_GLANCE.ru.md", "второй DOI перенаправляет на сайт издателя")):
                p = os.path.join(tmp, page)
                text = open(p, encoding="utf-8").read()
                figure = next(x for x in text.split("\n") if "<img" in x and "ecosystem-flow-2026q4" in x)
                open(p, "w", encoding="utf-8").write(text.replace(caution, "").replace(figure, "[figure](assets/infographics/ecosystem-flow-2026q4.%s.svg)" % lang))
                got = verify_no_loss.kept(tmp)
                self.assertIn("%s: %s" % (page, caution), got["H10_cautions_missing"])
                self.assertIn("ecosystem-flow-2026q4.%s.svg (%s) is on no page" % (lang, lang), got["H11_figures_not_displayed"])

    def test_hard_checks_pass(self):
        r = subprocess.run([sys.executable, "tools/verify_no_loss.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])
        self.assertIn("RESULT: PASS", r.stdout)

    def test_visuals_build_and_fit(self):
        """The generator aborts when a label does not fit its container or a font is too small."""
        for tool in ("tools/build_visuals.py", "tools/build_diagrams.py"):
            r = subprocess.run([sys.executable, tool], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, tool + ": " + r.stdout[-2000:] + r.stderr[-2000:])

    def test_every_diagram_has_both_languages_and_metadata(self):
        d = os.path.join(ROOT, "docs", "assets", "diagrams")
        names = sorted(n for n in os.listdir(d) if n.endswith(".svg"))
        all_names = set(os.listdir(d))
        for n in names:
            twin = n.replace(".en.svg", ".ru.svg") if n.endswith(".en.svg") else n.replace(".ru.svg", ".en.svg")
            self.assertIn(twin, all_names, "missing language twin for " + n)
            svg = open(os.path.join(d, n), encoding="utf-8").read()
            for need in ("<title", "<desc", "viewBox", 'role="img"'):
                self.assertIn(need, svg, n + " lacks " + need)

    def test_readme_excerpts_are_in_sync_with_docs(self):
        """README sections pulled from docs/ must equal a fresh build (no hand edits, no drift)."""
        before = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in ("README.md", "README.ru.md")}
        r = subprocess.run([sys.executable, "tools/build_readme_excerpts.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        for f, old in before.items():
            self.assertEqual(old, open(os.path.join(ROOT, f), encoding="utf-8").read(), f + " excerpts are stale")

    def test_every_page_has_a_twin_and_backlinks(self):
        docs = os.path.join(ROOT, "docs")
        for name in sorted(os.listdir(docs)):
            if not name.endswith(".md"):
                continue
            twin = name[:-6] + ".md" if name.endswith(".ru.md") else name[:-3] + ".ru.md"
            self.assertTrue(os.path.exists(os.path.join(docs, twin)), "missing language twin for " + name)
            head = open(os.path.join(docs, name), encoding="utf-8").read().split("\n")[:4]
            self.assertIn(twin, head[0], "no language switch on line 1 of " + name)
            self.assertIn("README", head[2], "no back-link to the index on line 3 of " + name)


if __name__ == "__main__":
    unittest.main()
