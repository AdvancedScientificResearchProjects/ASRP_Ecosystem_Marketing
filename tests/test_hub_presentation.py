"""Front-page numbers, hub figures and knowledge views: computed, current, legible, and the same in both languages."""
import glob
import os
import re
import subprocess
import sys
import unittest

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import hub_numbers  # noqa: E402
from svgkit import text_width  # noqa: E402


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def run(*args):
    return subprocess.run([sys.executable] + list(args), capture_output=True, text=True, cwd=ROOT)


class HubPresentationTest(unittest.TestCase):
    def test_generated_files_are_current(self):
        for tool in ("tools/build_hub_presentation.py", "tools/build_knowledge_views.py"):
            r = run(tool, "--check")
            self.assertEqual(r.returncode, 0, tool + ": " + r.stdout + r.stderr)

    def test_corner_locators_follow_the_pages(self):
        r = run("tools/relocate_knowledge_locators.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_counts_match_the_corner_manifest(self):
        n = hub_numbers.all_numbers()
        man = yaml.safe_load(read("knowledge/manifest.yaml"))["counts"]
        self.assertEqual(n["corner_findings"], man["findings"])
        self.assertEqual(n["corner_proven"], man["record_status_proven"])
        self.assertEqual(n["corner_stated"], man["record_status_stated"])
        self.assertEqual(n["corner_open"], man["record_status_open"])
        self.assertEqual(n["corner_sources"], man["sources"])
        self.assertEqual(n["corner_documents"], man["documents"])
        self.assertEqual(n["self_graded"], n["self_verified"] + n["self_stated"] + n["self_not_verified"] + n["self_other"])

    def test_readme_twins_have_the_same_structure(self):
        en, ru = read("README.md"), read("README.ru.md")
        self.assertEqual(len(re.findall(r"(?m)^## ", en)), len(re.findall(r"(?m)^## ", ru)))
        self.assertEqual(re.findall(r"<!-- hub:(\w+) -->", en), re.findall(r"<!-- hub:(\w+) -->", ru))
        self.assertEqual(re.findall(r"<!-- hub-block:(\w+) -->", en), re.findall(r"<!-- hub-block:(\w+) -->", ru))
        figs = lambda t, lang: [re.sub(r"\.%s\.svg$" % lang, "", f) for f in re.findall(r'<img src="([^"]+\.svg)"', t)
                                if f.endswith(".%s.svg" % lang)]
        self.assertEqual(figs(en, "en"), figs(ru, "ru"))

    def test_hub_figures_are_legible(self):
        svgs = sorted(glob.glob(os.path.join(ROOT, "docs/assets/hub/*.svg")))
        self.assertEqual(len(svgs), 12)
        for p in svgs:
            with open(p, encoding="utf-8") as fh:
                raw = fh.read()
            w = 480 if "-mobile." in p else 960
            self.assertIn("viewBox='0 0 %d " % w, raw, p)
            self.assertIn("<title", raw)
            self.assertIn("<desc", raw)
            self.assertIn("prefers-color-scheme: dark", raw, "no dark variant: " + p)
            self.assertTrue(os.path.exists(p[:-4] + ".png"), "no PNG twin: " + p)
            for m in re.finditer(r"<text x='([\d.]+)' y='[\d.]+' font-size='(\d+)' font-weight='(\d+)' "
                                 r"text-anchor='(\w+)' class='\w+'>([^<]*)</text>", raw):
                x, size, weight, anchor, s = float(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4), m.group(5)
                self.assertGreaterEqual(size, 15, p)
                tw = text_width(s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"), size, weight >= 600)
                left, right = (x, x + tw) if anchor == "start" else (x - tw, x)
                self.assertGreaterEqual(left, 8, "%s: %r leaves the canvas" % (os.path.basename(p), s))
                self.assertLessEqual(right, w - 8, "%s: %r leaves the canvas" % (os.path.basename(p), s))

    def test_banner_says_applications_not_patents(self):
        for lang in ("en", "ru"):
            raw = read("docs/assets/banner/hero-banner.%s.svg" % lang)
            self.assertNotRegex(raw, r"\d+ patents|\d+ патентов")

    def test_public_views_do_not_quote_open_records(self):
        cfg = yaml.safe_load(read(".asrp/knowledge-views.yaml"))
        self.assertTrue(cfg["hub_public"], "this repository is public; the flag must say so")
        views = read("docs/knowledge/README.md") + read("docs/knowledge/README.ru.md")
        for c in yaml.safe_load(read("knowledge/claims.yaml"))["claims"]:
            if (c.get("verification") or {}).get("semantic") != "pass":
                self.assertNotIn(c["claim_en"][:80], views, c["id"])
                self.assertNotIn(c["claim_ru"][:80], views, c["id"])
        for f in hub_numbers.findings():
            if f["record_status"] == "open":
                self.assertNotIn(f["claim_en"][:80], views, f["id"])

    def test_no_new_email_addresses(self):
        files = ["README.md", "README.ru.md", "AGENTS.md", "SECURITY.md", "SECURITY.ru.md", "CONTRIBUTING.md",
                 "CONTRIBUTING.ru.md"] + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "docs/knowledge/*.md"))]
        for rel in files:
            for m in re.findall(r"[\w.+-]+@[\w-]+\.[a-z]{2,}\b", read(rel)):
                self.assertEqual(m, "info@asrp.tech", rel)


if __name__ == "__main__":
    unittest.main()
