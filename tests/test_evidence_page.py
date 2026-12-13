"""The page "How much of this holds up": computed from knowledge/, current, legible, reached from the README by one link.

Needs PyYAML (knowledge/ is YAML); without it the tests are skipped, as the corner itself cannot be read.
"""
import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
try:
    import yaml  # noqa: F401
    HAVE_YAML = True
except ImportError:
    HAVE_YAML = False
from svgkit import FS_MIN  # noqa: E402


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def run(*args):
    return subprocess.run([sys.executable] + list(args), capture_output=True, text=True, cwd=ROOT)


class ReadmeLinkTest(unittest.TestCase):
    def test_readme_links_the_page_once_and_shows_no_hub_figure(self):
        for rel, page in (("README.md", "docs/HOW_MUCH_HOLDS_UP.md"), ("README.ru.md", "docs/HOW_MUCH_HOLDS_UP.ru.md")):
            text = read(rel)
            self.assertEqual(text.count("](%s)" % page), 1, rel)
            self.assertNotIn("docs/assets/hub/", text, rel)


@unittest.skipUnless(HAVE_YAML, "PyYAML not installed")
class EvidencePageTest(unittest.TestCase):
    def test_generated_files_are_current(self):
        for tool in ("tools/build_evidence_page.py", "tools/build_knowledge_views.py"):
            r = run(tool, "--check")
            self.assertEqual(r.returncode, 0, tool + ": " + r.stdout + r.stderr)

    def test_corner_locators_follow_the_pages(self):
        r = run("tools/relocate_knowledge_locators.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_counts_match_the_corner_manifest(self):
        import hub_numbers
        n = hub_numbers.all_numbers()
        man = yaml.safe_load(read("knowledge/manifest.yaml"))["counts"]
        self.assertEqual(n["corner_findings"], man["findings"])
        self.assertEqual(n["corner_proven"], man["record_status_proven"])
        self.assertEqual(n["corner_stated"], man["record_status_stated"])
        self.assertEqual(n["corner_open"], man["record_status_open"])
        self.assertEqual(n["self_graded"], n["self_verified"] + n["self_stated"] + n["self_not_verified"] + n["self_other"])

    def test_page_twins_have_the_same_structure(self):
        en, ru = read("docs/HOW_MUCH_HOLDS_UP.md"), read("docs/HOW_MUCH_HOLDS_UP.ru.md")
        self.assertEqual(re.findall(r"(?m)^#+ ", en), re.findall(r"(?m)^#+ ", ru))
        stems = lambda t, lang: re.findall(r'<img src="assets/hub/([\w-]+)\.%s\.svg"' % lang, t)
        self.assertEqual(stems(en, "en"), stems(ru, "ru"))
        self.assertEqual(len(stems(en, "en")), 3)

    def test_hub_figures_use_the_kit_and_have_png_twins(self):
        svgs = sorted(glob.glob(os.path.join(ROOT, "docs/assets/hub/*.svg")))
        self.assertEqual(len(svgs), 12)
        for p in svgs:
            raw = read(os.path.relpath(p, ROOT))
            w = 480 if "-mobile." in p else 1200
            self.assertIn('viewBox="0 0 %d ' % w, raw, p)
            for need in ("<title", "<desc", 'role="img"', "url(#bg)"):
                self.assertIn(need, raw, p + " lacks " + need)
            self.assertGreaterEqual(min(float(x) for x in re.findall(r"font-size='([\d.]+)'", raw)), FS_MIN, p)
            self.assertTrue(os.path.exists(p[:-4] + ".png"), "no PNG twin: " + p)

    def test_public_views_do_not_quote_open_records(self):
        import hub_numbers
        views = read("docs/knowledge/README.md") + read("docs/knowledge/README.ru.md")
        for c in yaml.safe_load(read("knowledge/claims.yaml"))["claims"]:
            if (c.get("verification") or {}).get("semantic") != "pass":
                self.assertNotIn(c["claim_en"][:80], views, c["id"])
                self.assertNotIn(c["claim_ru"][:80], views, c["id"])
        for f in hub_numbers.findings():
            if f["record_status"] == "open":
                self.assertNotIn(f["claim_en"][:80], views, f["id"])

    def test_no_new_email_addresses(self):
        files = ["docs/HOW_MUCH_HOLDS_UP.md", "docs/HOW_MUCH_HOLDS_UP.ru.md"] + \
            [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "docs/knowledge/*.md"))]
        for rel in files:
            self.assertEqual(re.findall(r"[\w.+-]+@[\w-]+\.[a-z]{2,}\b", read(rel)), [], rel)


if __name__ == "__main__":
    unittest.main()
