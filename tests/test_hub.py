"""The main page stays a short hub, and the navigation is generated and current."""
import os
import re
import subprocess
import sys
import unittest
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_ecosystem  # noqa: E402
import build_header  # noqa: E402
import build_nav  # noqa: E402
import money_wheel  # noqa: E402

HUBS = ("README.md", "README.ru.md")
MAX_CHARS = 25000
FIGURES = ["hero-banner", "19-money-wheel", "21-eight-contours"]
MAP = {"README.md": "](docs/STATUS_TODAY.md#all-projects-on-one-map)", "README.ru.md": "](docs/STATUS_TODAY.ru.md#все-проекты-на-одной-карте)"}
FIRST = 15000          # readers and AI assistants that cut a page keep about this much
MUST_COME_FIRST = {
    "README.md": ("Advanced Scientific Research Projects (ASRP)", "USD 1,480 to 9,990", "USD 3,500", "you pass a course, ASRP accredits you", "umbrella is being built",
                  "**[8. Grants and funds]", "What this page does not claim", "info@asrp.tech", "## Where to read more"),
    "README.ru.md": ("Advanced Scientific Research Projects (ASRP)", "от 1 480 до 9 990 долларов", "3 500 долларов", "вы проходите курс, ASRP аккредитует вас", "Общая сеть ещё строится",
                     "**[8. Гранты и фонды]", "Чего эта страница не утверждает", "info@asrp.tech", "## Где читать дальше"),
}

# Where the main page names each project of the header; the wording of its row in the stage table.
IN_TABLE = {"education": "Arcanum12th school", "media": "[ASRP.media]", "science": "ASRP.science", "art": "[ASRP.art]", "daat": "DAAT crystal",
            "inspira": "Inspira-X", "gfs": "(GFS)", "gms": "(GMS) as a network", "uap": "open UAP study"}
SVG = "{http://www.w3.org/2000/svg}"


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


class HubTest(unittest.TestCase):
    def test_size_and_figures(self):
        for page in HUBS:
            text = read(page)
            self.assertLessEqual(len(text), MAX_CHARS, page + " has outgrown the hub; move text to a detail page")
            self.assertNotIn("<details", text, page + ": a folded copy belongs on a detail page")
            figures = re.findall(r"<img\b[^>]*>", text)
            self.assertEqual([re.search(r"/([\w-]+)\.(?:en|ru)\.svg", f).group(1) for f in figures], FIGURES, page + ": the large project map lives on STATUS_TODAY")
            for f in figures:
                self.assertIn('width="100%"', f, page)

    def test_key_facts_come_first(self):
        for page, needles in MUST_COME_FIRST.items():
            head = read(page)[:FIRST].replace("\u00a0", " ")
            for n in needles:
                self.assertIn(n, head, "%s: not within the first %d characters" % (page, FIRST))

    def test_project_map_is_one_click_away(self):
        for page, needle in MAP.items():
            self.assertIn(needle, read(page), page)

    def test_school_programmes_are_counted_from_the_school_page(self):
        """The main page and llms.txt say how many of the courses on sale have a finished programme."""
        rows = [x.split("|") for x in read("docs/SCHOOL.md").split("\n") if re.match(r"\| \*\*.+\| (?:[\d,]+|not on sale) \| ", x)]
        sale = [r[4].strip() for r in rows if r[3].strip() != "not on sale"]
        ready = sum(x.startswith("ready") for x in sale)
        en = "%d courses, USD 1,480 to 9,990 (published price); %d have a finished programme, %d are still being written" % (len(sale), ready, len(sale) - ready)
        self.assertIn(en, read("README.md"))
        self.assertIn(en, read("llms.txt"))
        self.assertIn("у %d программа готова, у %d ещё пишется" % (ready, len(sale) - ready), read("README.ru.md"))

    def test_wheel_links_end_at_their_cards(self):
        """A link drawn to a neighbouring card is caught (the phone wheel once sent crowdfunding to GFS and the exchange)."""
        for lang in ("en", "ru"):
            for draw in (money_wheel.desktop, money_wheel.phone_full):
                f, _ = draw(lang)
                self.assertEqual(money_wheel.misdrawn(f), [])
                x, y, w, h = f.boxes["gms"][0]
                f.links = [(i, a, (x + w / 2, y + h + 7) if i == "L29" else b) for i, a, b in f.links]
                self.assertEqual(money_wheel.misdrawn(f), ["L29: the to end is not at shop"])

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


class HeaderTest(unittest.TestCase):
    """The header on disk against the stage table of the main page and the data behind it."""

    def setUp(self):
        self.svg = {n: read("docs/assets/banner/" + n) for n in ("hero-banner%s.%s.svg" % (m, x) for m in ("", "-mobile") for x in ("en", "ru"))}

    def test_header_is_current(self):
        self.assertEqual(build_header.main(["--check"]), 0)

    def test_stage_on_the_header_is_the_stage_in_the_data(self):
        block = read("README.md").split("<!-- hub-parts:start -->")[1].split("<!-- hub-parts:end -->")[0]
        table = {}
        for stage, names in build_ecosystem.STAGE.items():
            row = re.search(r"(?m)^\| \*\*%s\*\* \| (.*) \|$" % re.escape(names[0]), block).group(1)
            table.update({k: stage for k, words in IN_TABLE.items() if words in row})
        self.assertEqual(table, build_header.stages())
        for name, svg in self.svg.items():
            groups = [g for g in ET.fromstring(svg).iter(SVG + "g") if g.get("data-project")]
            self.assertEqual(sorted(g.get("data-project") for g in groups), sorted(table), name)
            for g in groups:
                k = g.get("data-project")
                self.assertEqual(g.get("data-stage"), table[k], "%s: %s" % (name, k))
                self.assertEqual("".join(g.itertext()), build_header.PROJECTS[k][0], name)
                strokes = {e.get("stroke") for e in g.iter() if e.get("stroke")}
                self.assertEqual(strokes, {build_header.STAGE[table[k]]}, "%s: %s is not drawn in the colour of its stage" % (name, k))

    def test_a_changed_stage_changes_the_header(self):
        for k, (_, key) in build_header.PROJECTS.items():
            hub = build_ecosystem.Hub()
            part = next(p for p in hub.d["parts"] if key in (p["ref"], p.get("page")))
            new = "built" if hub.stage(part["ref"]) != "built" else "on"
            if part["ref"].startswith("fixed:"):
                part["ref"] = "fixed:" + new
            else:
                hub.stages[part["ref"]] = new
            for name, (svg, _) in build_header.outputs(hub).items():
                self.assertNotEqual(svg, self.svg[name], "%s: %s" % (name, k))

    def test_every_icon_is_named(self):
        for name, svg in self.svg.items():
            root = ET.fromstring(svg)
            texts, desc = ["".join(t.itertext()) for t in root.iter(SVG + "text")], root.find(SVG + "desc").text
            icons = [g.get("data-icon") for g in root.iter(SVG + "g") if g.get("data-icon")]
            self.assertEqual(sorted(icons), sorted(build_header.PROJECTS), name)
            for k in icons:
                label = build_header.PROJECTS[k][0]
                self.assertTrue(label in texts and label in desc, "%s: %s has no name" % (name, k))

    def test_text_is_readable_and_in_one_font(self):
        for name, svg in self.svg.items():
            width = float(re.search(r'viewBox="0 0 (\S+)', svg).group(1))
            shown = 324 if "-mobile" in name else 830          # the column of a page on GitHub; a 390 px phone leaves 324
            sizes = [float(x) for x in re.findall(r"font-size[=:]\s*['\"]?([\d.]+)", svg)]
            self.assertEqual(svg.count("<text"), len(sizes), name)
            self.assertGreaterEqual(min(sizes) * shown / width, 11, name)
            self.assertEqual(re.findall(r'font-family="([^"]*)"', svg), [build_header.SANS], name)
            self.assertNotIn("font-family:", svg, name)


if __name__ == "__main__":
    unittest.main()
