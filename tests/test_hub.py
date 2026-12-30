"""The main page stays a short hub, and the navigation is generated and current."""
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_nav  # noqa: E402

HUBS = ("README.md", "README.ru.md")
MAX_CHARS = 25000
FIRST = 15000          # readers and AI assistants that cut a page keep about this much
MUST_COME_FIRST = {
    "README.md": ("Advanced Scientific Research Projects (ASRP)", "USD 1,480 to 9,990", "USD 3,500", "you pass a course, ASRP accredits you", "umbrella is being built",
                  "**[8. Grants and funds]", "What this page does not claim", "info@asrp.tech", "## Where to read more"),
    "README.ru.md": ("Advanced Scientific Research Projects (ASRP)", "от 1 480 до 9 990 долларов", "3 500 долларов", "вы проходите курс, ASRP аккредитует вас", "Зонтик ещё строится",
                     "**[8. Гранты и фонды]", "Чего эта страница не утверждает", "info@asrp.tech", "## Где читать дальше"),
}


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


class HubTest(unittest.TestCase):
    def test_size_and_figures(self):
        for page in HUBS:
            text = read(page)
            self.assertLessEqual(len(text), MAX_CHARS, page + " has outgrown the hub; move text to a detail page")
            self.assertNotIn("<details", text, page + ": a folded copy belongs on a detail page")
            figures = re.findall(r"<img\b[^>]*>", text)
            self.assertLessEqual(len(figures), 5, page)
            for f in figures:
                self.assertIn('width="100%"', f, page)

    def test_key_facts_come_first(self):
        for page, needles in MUST_COME_FIRST.items():
            head = read(page)[:FIRST].replace("\u00a0", " ")
            for n in needles:
                self.assertIn(n, head, "%s: not within the first %d characters" % (page, FIRST))

    def test_navigation_is_current(self):
        out, bad = build_nav.outputs()
        self.assertEqual(bad, [])
        self.assertEqual([p for p, t in out.items() if read(p) != t], [], "run python3 tools/build_nav.py")

    def test_every_docs_page_is_one_click_from_the_hub(self):
        for page, tail in (("README.md", ".md"), ("README.ru.md", ".ru.md")):
            text = read(page)
            for stem in build_nav.ENTRY:
                if stem not in [u["page"] for u in build_nav.MAP["unlisted"]]:
                    self.assertIn("](%s%s)" % (stem, tail), text)

    def test_old_section_map_is_current(self):
        r = subprocess.run([sys.executable, "tools/build_legacy_map.py", "--check"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
