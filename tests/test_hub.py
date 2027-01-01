"""The main page stays a short hub, and the navigation is generated and current."""
import json
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_ecosystem  # noqa: E402
import build_header  # noqa: E402
import build_nav  # noqa: E402
import ecosystem_pictures  # noqa: E402
import money_wheel  # noqa: E402

HUBS = ("README.md", "README.ru.md")
MAX_CHARS = 24000
DOORS = 10            # picture doors of the main page (tools/build_cards.py)
CONNECT = {"README.md": "](docs/HOW_PROJECTS_CONNECT.md)", "README.ru.md": "](docs/HOW_PROJECTS_CONNECT.ru.md)"}
FIRST = 15000          # readers and AI assistants that cut a page keep about this much
MUST_COME_FIRST = {
    "README.md": ("Advanced Scientific Research Projects (ASRP)", "early-stage private research group", "### Strategic thesis", "## What is inside",
                  "7 patent applications (not granted)", "](docs/README.md)"),
    "README.ru.md": ("Advanced Scientific Research Projects (ASRP)", "частная исследовательская группа на ранней стадии", "### Стратегический тезис", "## Что внутри",
                     "7 патентных заявок (не выданы)", "](docs/README.ru.md)"),
}
ORDER = {
    "README.md": ["What is inside", "Start here", "License", "Contact information", "Disclaimer"],
    "README.ru.md": ["Что внутри", "С чего начать", "Лицензия", "Контактная информация", "Оговорка"],
}

# Each project of the header; the wording of its row in the stage table.
IN_TABLE = {"education": "Arcanum12th school", "media": "[ASRP.media]", "science": "ASRP.science", "art": "[ASRP.art]", "daat": "DAAT crystal",
            "inspira": "Inspira-X", "gfs": "(GFS)", "gms": "(GMS) as a network", "uap": "open UAP study"}
SVG = "{http://www.w3.org/2000/svg}"


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


class HubTest(unittest.TestCase):
    def test_network_stage_in_machine_summary(self):
        hub = build_ecosystem.Hub()
        item = next(x for x in hub.d["parts"] if x["page"] == "docs/PRODUCT_GMS")
        stage = build_ecosystem.STAGE[hub.stage(item["ref"])][0]
        text = Path(ROOT, "llms.txt").read_text(encoding="utf-8")
        self.assertIn(f"(GMS) is the umbrella network ({stage})", text)
        self.assertNotIn("umbrella network being built", text)

    def test_inner_illustrations_have_matching_captions_and_distinct_scenes(self):
        scenes = set()
        drawings = {}
        for pages in json.loads(read("docs/data/doors.json"))["doors"].values():
            for page, item in pages.items():
                key = item["scene"]
                self.assertNotIn(key, scenes, page)
                scenes.add(key)
                base = page if "/" in page else "docs/" + page
                for lang, suffix in (("ru", ".ru.md"), ("en", ".md")):
                    body = read(base + suffix)
                    self.assertIn(item[lang]["desc"], body, base + suffix)
                    images = re.findall(r'assets/sections/(open-[^"]+?\.svg)"', body)
                    self.assertEqual(len(images), 2, base + suffix)
                    for name in images:
                        root = ET.fromstring(read("docs/assets/sections/" + name))
                        labels = [node.text for node in root.iter(SVG + "text")]
                        for line in item[lang]["head"] + [item[lang]["sub"]]:
                            self.assertIn(line, labels, name)
                        # Compare the rendered drawing itself, excluding the translated title,
                        # page-specific sky and the scaling of the mobile layout.
                        art = [g for g in root.iter(SVG + "g") if g.find(SVG + "style") is not None]
                        self.assertEqual(len(art), 1, name)
                        shape = art[0].find(SVG + "g")
                        self.assertIsNotNone(shape, name)
                        self.assertGreater(len(shape), 0, name)
                        signature = ET.tostring(shape)
                        self.assertTrue(drawings.setdefault(key, signature) == signature, name)
        self.assertEqual(len(set(drawings.values())), len(scenes))

    def test_current_team_order(self):
        # Leadership profiles follow the order in whitepaper/README.ru.md.
        # Author credits on individual papers and the Q2 graph are historical records.
        portraits = ["valeria-ovseannicova", "mykhailo-kapustin", "denis-banchenko"]
        for lang, names in (("ru", ["Валерия Овсянникова", "Михаил Капустин", "Денис Банченко"]),
                            ("en", ["Valeria Ovseannicova", "Mykhailo Kapustin", "Denis Banchenko"])):
            suffix = ".ru.md" if lang == "ru" else ".md"
            for page in ("TEAM", "ASRP_IN_FIVE_MINUTES"):
                path = "docs/" + page + suffix
                self.assertEqual(re.findall(r'assets/team/([a-z-]+)\.png', read(path)), portraits, path)
            for page in ("sections/COMPANY", "AT_A_GLANCE"):
                path = "docs/" + page + suffix
                text = read(path)
                self.assertEqual(sorted(names, key=text.index), names, path)
            for size in ("", "-mobile"):
                path = f"docs/assets/sections/facts-team{size}.{lang}.svg"
                root = ET.fromstring(read(path))
                visible = ["".join(node.itertext()) for node in root.iter(SVG + "text")]
                self.assertEqual([name for name in visible if name in names], names, path)
        team = json.loads(read("graph/asrp_kumu.json"))["about"]["team_now"]
        self.assertEqual(team["ids"], ["p-vo", "p-mk", "p-db"])

    def test_size_and_figures(self):
        for page in HUBS:
            text = read(page)
            self.assertLessEqual(len(text), MAX_CHARS, page + " has outgrown the hub; move text to a detail page")
            self.assertLessEqual(text.count("<details"), 1, page + ": only the header is described on the main page")
            figures = [f for f in re.findall(r"<img\b[^>]*>", text) if "/icons/" not in f]
            self.assertIn("hero-banner", figures[0], page)
            self.assertIn('width="100%"', figures[0], page)
            self.assertTrue(all("/assets/cards/" in f and re.search('alt="[^"]+"', f) for f in figures[1:]), page + ": large pictures live on detail pages")
            doors = re.findall(r'<a href="(docs/sections/[^"]+)"><img src="(docs/assets/cards/[^"]+)"', text)
            self.assertEqual((len(doors), len(figures) - 1), (DOORS, DOORS), page + ": every card is a link to a section")
            for target, card in doors:
                self.assertTrue(os.path.exists(os.path.join(ROOT, target)) and os.path.exists(os.path.join(ROOT, card)), (target, card))

    def test_key_facts_come_first(self):
        for page, needles in MUST_COME_FIRST.items():
            head = read(page)[:FIRST].replace("\u00a0", " ")
            for n in needles:
                self.assertIn(n, head, "%s: not within the first %d characters" % (page, FIRST))

    def test_sections_stand_in_the_agreed_order(self):
        for page, heads in ORDER.items():
            self.assertEqual(re.findall(r"(?m)^## (.+)$", read(page)), heads, page)

    def test_connections_are_one_click_away(self):
        for page, needle in CONNECT.items():
            self.assertIn(needle, read(page), page)

    def test_school_programmes_are_counted_from_the_school_page(self):
        """The full list and llms.txt say how many of the courses on sale have a finished programme."""
        rows = [x.split("|") for x in read("docs/SCHOOL.md").split("\n") if re.match(r"\| \*\*.+\| (?:[\d,]+|not on sale) \| ", x)]
        sale = [r[4].strip() for r in rows if r[3].strip() != "not on sale"]
        ready = sum(x.startswith("ready") for x in sale)
        en = "%d courses, USD 1,480 to 9,990 (published price); %d have a finished programme, %d are still being written" % (len(sale), ready, len(sale) - ready)
        self.assertIn(en, read("docs/WHAT_ASRP_SELLS.md"))
        self.assertIn(en, read("llms.txt"))
        self.assertIn("у %d программа готова, у %d ещё пишется" % (ready, len(sale) - ready), read("docs/WHAT_ASRP_SELLS.ru.md"))

    def test_wheel_links_end_at_their_cards(self):
        """A link drawn to a neighbouring card is caught (the phone wheel once sent crowdfunding to GFS and the exchange)."""
        for lang in ("en", "ru"):
            for draw in (money_wheel.desktop, money_wheel.phone_full):
                f, _ = draw(lang)
                self.assertEqual(money_wheel.misdrawn(f), [])
                x, y, w, h = f.boxes["gms"][0]
                f.links = [(i, a, (x + w / 2, y + h + 7) if i == "L29" else b) for i, a, b in f.links]
                self.assertEqual(money_wheel.misdrawn(f), ["L29: the to end is not at shop"])

    def test_section_and_link_pages_are_current(self):
        for tool in ("build_links_page.py", "build_sections.py", "build_doors.py"):
            args = ["--check", "--text-only"] if tool == "build_doors.py" else ["--check"]
            r = subprocess.run([sys.executable, "-S", os.path.join(ROOT, "tools", tool), *args], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_navigation_is_current(self):
        out, bad = build_nav.outputs()
        self.assertEqual(bad, [])
        self.assertEqual([p for p, t in out.items() if read(p) != t], [], "run python3 tools/build_nav.py")

    def test_every_page_is_two_clicks_from_the_main_page(self):
        """Main page -> section page -> page, and one click from the list of all pages."""
        unlisted = [u["page"] for u in build_nav.MAP["unlisted"]]
        for lang, tail in (("en", ".md"), ("ru", ".ru.md")):
            links = {p: {os.path.normpath(os.path.join(os.path.dirname(p), x)) for x in re.findall(r"(?:\]\(|href=\")([^)#\"\s]+)", read(p))}
                     for p in ["README" + tail, "docs/README" + tail] + [s["file"] + tail for s in build_nav.MAP["sections"]]}
            for s in build_nav.MAP["sections"]:
                self.assertIn(s["file"] + tail, links["README" + tail], "no door to a section")
                self.assertIn("docs/README" + tail, links["README" + tail], "no way to the list of all pages")
                for p in s["pages"]:
                    if p["page"] not in unlisted:
                        self.assertIn(p["page"] + tail, links[s["file"] + tail], "not on its section page")
                        self.assertIn(p["page"] + tail, links["docs/README" + tail], "not on the site map")

    def test_every_page_leads_on(self):
        """A path back at the top, the pages of the section, and a way forward at the bottom; no page without an entry."""
        sections = {s["file"] for s in build_nav.MAP["sections"]}
        for folder in ("docs", "docs/sections"):
            for name in sorted(os.listdir(os.path.join(ROOT, folder))):
                stem = "%s/%s" % (folder, re.sub(r"(\.ru)?\.md$", "", name))
                if not name.endswith(".md") or stem == "docs/README" or stem in build_nav.MAP["frozen"]:
                    continue
                self.assertTrue(stem in build_nav.ENTRY or stem in sections, stem + " is in no section of docs/data/site_map.json")
                text = read(folder + "/" + name)
                self.assertIn("README.ru.md" if name.endswith(".ru.md") else "README.md", text[:900], name + ": no path back at the top")
                if folder == "docs/sections":
                    self.assertTrue(re.search(r"(?m)^## (Куда дальше|Where next)", text), name + ": no way on at the bottom")
                    continue
                self.assertIn(build_nav.P_START, text, name + ": no links at the bottom")
                if stem in build_nav.ENTRY and "<!-- nav:start -->" not in text and len(build_nav.SECTION[stem]["pages"]) > 1:
                    self.assertIn(build_nav.M_START, text, name + ": no section menu")

    def test_pictures_on_the_doors_lead_somewhere(self):
        """GitHub links a bare picture to its own file; an icon must lead to its section instead."""
        for page in HUBS:
            bare = re.findall(r'(?<!<picture>)<img src="[^"]*/icons/', read(page))
            self.assertEqual(bare, [], page + ": GitHub would link this icon to its own file")
        for page in ["docs/README.md", "docs/README.ru.md"]:
            text = read(page)
            icons = re.findall(r'<img src="[^"]*/icons/', text)
            self.assertEqual(len(icons), len(re.findall(r'<a href="[^"]*sections/[^"]*"><img src="[^"]*/icons/', text)), page)
            self.assertGreaterEqual(len(icons), len(build_nav.MAP["sections"]), page)

    def test_everything_asrp_sells_is_on_the_full_list(self):
        """Each item of docs/data/hub.json, by name: one row of the full list."""
        items = list(build_ecosystem.Hub().items())
        self.assertGreater(len(items), 30)
        for lang, tail in (("en", ".md"), ("ru", ".ru.md")):
            rows = [r for r in read("docs/WHAT_ASRP_SELLS" + tail).split("\n") if r.startswith("| ")]
            for _, x, _ in items:
                self.assertEqual(sum(x[lang] in r.split("|")[1] for r in rows), 1, "%s: %s in the full list" % (lang, x[lang]))
            for x in items:
                if x[1].get("sale"):
                    self.assertIn(x[1][lang], read("docs/WHAT_ASRP_SELLS" + tail).split("\n## ")[1], "on sale today, but not in the first list")

    def test_russian_and_english_pages_have_the_same_headings_and_page_links(self):
        """A block written in one language only (a list of projects, a cover, a link to a project page) is a lost block
        for the reader of the other one. Menus written by the builders are left out: they are checked elsewhere."""
        import re
        def body(t):
            return re.sub(r"<!-- section-nav:start -->.*?<!-- section-nav:end -->|<!-- page-nav:start -->.*?<!-- page-nav:end -->", "", t, flags=re.S)
        def pages(t):
            found = set()
            for u in re.findall(r"\]\(([^)\s]+)\)", t):
                u = u.split("#")[0]
                if u and not u.startswith("http") and u.endswith(".md"):
                    found.add(u.replace(".ru.md", ".md"))
            return found
        bad = []
        import pathlib
        root = pathlib.Path(ROOT)
        for ru in sorted(list((root / "docs").glob("*.ru.md")) + list((root / "docs" / "sections").glob("*.ru.md")) + [root / "README.ru.md"]):
            en = ru.with_name(ru.name.replace(".ru.md", ".md"))
            a, b = body(ru.read_text(encoding="utf-8")), body(en.read_text(encoding="utf-8"))
            ha, hb = len(re.findall(r"^#{2,4} ", a, re.M)), len(re.findall(r"^#{2,4} ", b, re.M))
            if ha != hb:
                bad.append(f"{ru.name}: {ha} headings in Russian, {hb} in English")
            if pages(a) != pages(b):
                bad.append(f"{ru.name}: page links differ: {sorted(pages(a) ^ pages(b))[:4]}")
        self.assertEqual(bad, [])

    def test_link_pictures_carry_the_captions_of_the_data(self):
        """The eight pictures of links are drawn by hand. Each must show, for every link of its group, the number and
        the short caption that docs/data/project_links.json holds (once per end of the link that lies in the group),
        and its description must name both projects, the caption and the stage of every link."""
        import collections, html, json
        d = json.loads(read("docs/data/project_links.json"))
        name = {p["id"]: p for p in d["projects"]}
        stage = {"ru": {"on": "есть сегодня", "plan": "в планах или строится"}, "en": {"on": "exists today", "plan": "planned or being built"}}
        for k, r in enumerate(d["regions"], 1):
            ids = {p["id"] for p in d["projects"] if p["region"] == r["id"]}
            links = [l for l in d["links"] if l["from"] in ids or l["to"] in ids]
            for lang in ("ru", "en"):
                seen = collections.Counter((str(l["n"]), l["short"][lang]) for l in links for end in ("from", "to") if l[end] in ids)
                told = sorted(("%s %s – %s: %s (%s)" % (l["n"], name[l["from"]][lang], name[l["to"]][lang], l["short"][lang], stage[lang][l["stage"]])).replace("\xa0", " ") for l in links)
                for phone in ("", "-mobile"):
                    path = "docs/assets/links/region-%d-%s%s.%s.svg" % (k, r["id"], phone, lang)
                    svg = read(path)
                    self.assertEqual(collections.Counter(re.findall(r"<text[^>]*>(\d+)</text><text[^>]*>([^<]+)</text>", svg)), seen, path + ": numbers and captions on the lines")
                    desc = html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", svg, re.S).group(1)).replace("\xa0", " ")
                    self.assertEqual(sorted(x.strip().rstrip(".") for x in desc.split(";") if x.strip()), told, path + ": the description")

    def test_old_section_map_is_current(self):
        r = subprocess.run([sys.executable, "tools/build_legacy_map.py", "--check"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class ProjectIncomeTest(unittest.TestCase):
    def test_every_project_and_catalogue_offer_has_one_home(self):
        hub = build_ecosystem.Hub()
        with open(os.path.join(ROOT, "docs/data/project_links.json"), encoding="utf-8") as f:
            projects = json.load(f)["projects"]
        entries = [e for g in hub.d["income"]["groups"] for e in g["entries"]]
        self.assertCountEqual([p["id"] for p in projects],
                              [key for e in entries for key in e["projects"]])
        keys = {e["projects"][0] for e in entries}
        for e in entries:
            for line in e["lines"]:
                self.assertIn(line, hub.line)
            for lang in ("ru", "en"):
                self.assertTrue(e["model_" + lang].strip())
        for lang in ("ru", "en"):
            overview = hub.income_by_project(lang)
            offers = list(hub.items())
            self.assertEqual(len(offers), sum(row.startswith("- ") for row in overview))
            for _, item, _ in offers:
                self.assertIn(item["income"], keys)
                start = "- " + hub.link(item, lang, "docs/") + " · "
                self.assertEqual(sum(row.startswith(start) for row in overview), 1, start)

    def test_project_terms_follow_the_catalogue_and_payment_model(self):
        hub = build_ecosystem.Hub()
        hub.line["L14"]["amount"]["high"] = 12345
        hub.line["L20"]["ru"] = "test-share"
        text = "\n".join(hub.income_by_project("ru"))
        self.assertIn("12 345", text.replace("\u00a0", " "))
        self.assertIn("test-share", text)

    def test_ad_placement_and_referrals_are_separate(self):
        groups = {g["id"]: g["items"] for g in build_ecosystem.Hub().d["pictures"]["money"]["ways"]}
        self.assertIn("ad placement", [x["en"] for x in groups["own"]])
        self.assertIn("referral fees", [x["en"] for x in groups["through"]])


class PicturesTest(unittest.TestCase):
    """The two pictures of connections and earning against docs/data/hub.json."""

    def test_pictures_are_current(self):
        self.assertEqual(ecosystem_pictures.main(["--check"]), 0)

    def test_a_changed_stage_changes_the_picture(self):
        before = ecosystem_pictures.outputs()
        for ref, new in (("line:L23", "plan"), ("node:school", "dev")):          # a link that runs; a project that runs
            hub = build_ecosystem.Hub()
            old = hub.stage
            hub.stage = lambda r, ref=ref, new=new, old=old: (new if r == ref else old(r))
            self.assertNotEqual(before, ecosystem_pictures.outputs(hub), ref)

    def test_every_group_has_a_labelled_link(self):
        p = build_ecosystem.Hub().d["pictures"]["projects"]
        ids = {g["id"] for g in p["groups"]} | {p["centre"]["id"]}
        self.assertEqual({i for k in p["links"] for i in (k["from"], k["to"])}, ids)
        for k in p["links"]:
            self.assertTrue(k["en"] and k["ru"], k)

    def test_the_caption_counts_the_working_links_of_the_picture(self):
        hub = build_ecosystem.Hub()
        p = hub.d["pictures"]["projects"]
        n = sum(hub.stage(k["ref"]) == "on" for k in p["links"])
        for lang, words, tail in (("en", ("One", "Two", "Three", "Four", "Five", "Six"), "links work today"), ("ru", ("Одна", "Две", "Три", "Четыре", "Пять", "Шесть"), "связ")):
            for key in ("text_", "alt_"):
                self.assertIn("%s %s" % (words[n - 1], tail), p[key + lang])

    def test_text_can_be_read(self):
        """At 830 px on a desktop and 324 px on a phone no word is smaller than 11 px."""
        for name, svg in ecosystem_pictures.outputs().items():
            root = ET.fromstring(svg)
            scale = (324 if "-mobile" in name else 830) / float(root.get("viewBox").split()[2])
            sizes = [float(x.get("font-size")) for x in root.iter(SVG + "text") if x.get("font-size")]
            self.assertTrue(sizes, name)
            self.assertGreaterEqual(min(sizes) * scale, 11, name)

    def test_advertising_is_income_only_in_the_plan(self):
        hub = build_ecosystem.Hub()
        self.assertEqual([hub.stage(x["ref"]) for _, x, _ in hub.items() if "dvertising" in x["en"]], ["plan"])
        self.assertIn("no advertiser income is on record", read("docs/WHAT_ASRP_SELLS.md"))
        self.assertIn("дохода от рекламодателей в записях нет", read("docs/WHAT_ASRP_SELLS.ru.md"))

    def test_no_page_says_that_all_projects_earn_in_one_circle(self):
        for page in [*HUBS, "llms.txt", *("docs/" + n for n in os.listdir(os.path.join(ROOT, "docs")) if n.endswith(".md"))]:
            for bad in ("earn through one circle", "зарабатывают одним кругом"):
                self.assertNotIn(bad, read(page), page)


class HeaderTest(unittest.TestCase):
    """The header on disk against the stage table of docs/STATUS_TODAY and the data behind it."""

    def setUp(self):
        self.svg = {n: read("docs/assets/banner/" + n) for n in ("hero-banner%s.%s.svg" % (m, x) for m in ("", "-mobile") for x in ("en", "ru"))}

    def test_main_header_animation_respects_reduced_motion(self):
        for name, svg in self.svg.items():
            self.assertIn("@keyframes", svg, name)
            self.assertIn("prefers-reduced-motion:reduce", svg, name)
            self.assertIn("animation:none!important", svg, name)
            ET.fromstring(svg)

    def test_header_is_current(self):
        self.assertEqual(build_header.main(["--check"]), 0)

    def test_stage_on_the_header_is_the_stage_in_the_data(self):
        block = read("docs/STATUS_TODAY.md").split("<!-- hub-parts:start -->")[1].split("<!-- hub-parts:end -->")[0]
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
