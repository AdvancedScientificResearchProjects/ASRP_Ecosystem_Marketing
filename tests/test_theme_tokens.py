"""Every generated figure draws in the family theme (tools/theme/asrp-dark.json, vendored from ASRP_Research_Hub).

  T1  colours: every colour in a generated SVG under docs/assets is a theme colour, one of the two derived tints of
      tools/svgkit.py (T1 = verified, T2 = blocked, both at 45 % on bg), white or black; case is ignored, opacity is
      free (fill-opacity, stroke-opacity, opacity) and so are none / url(#...) / currentColor
  T2  fonts: every font-family (attribute or CSS) is the theme's sans or mono stack
  T3  canvas of the drawn pictures: no earlier base colour in docs/assets/cards, docs/assets/sections and the link maps;
      the background gradient of each of them runs between theme colours

The README header (docs/assets/banner) is not checked: it follows the headers of the other ASRP repositories, which have
their own colours and font; tests/test_hub.py checks its stage colours and its font. The two pictures of the main page
(25 and 26, tools/ecosystem_pictures.py) stand under that header, are drawn with its helpers and share its colours.

The drawn pictures of the ten doors, of the sections and of the pages behind them (docs/assets/cards, docs/assets/sections)
and the three link maps of tools/project_maps.py stand on one navigation canvas, tools/theme/asrp-nav.json: the same background, glow and frame for every section. Test T3
checks that the background and the glow are exactly those tokens, that none of the earlier violet base colours is left,
and that the lilac of the arrow and of the divider is used for a stroked line and for nothing else. A drawn scene keeps the colours of its objects, and each door
keeps its own hue in its icon (shown with an icon and a name, never by colour alone).

docs/assets/interactive (the WebGL app) and the figures shown only on docs/VALUATION*.md (not ours: their generators
are left as their owner wrote them) are not checked.
"""
import html
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "docs", "assets")
THEME = json.load(open(os.path.join(ROOT, "tools", "theme", "asrp-dark.json"), encoding="utf-8"))
NAV = json.load(open(os.path.join(ROOT, "tools", "theme", "asrp-nav.json"), encoding="utf-8"))
ALLOWED = {c.lower() for c in THEME["colors"].values()} | {"#1d6956", "#763d44"} | {"#ffffff", "#fff", "#000000", "#000"}
NAMED_OK = {"none", "white", "black", "currentcolor", "transparent", "inherit"}
# drawn pictures with their own palette: the header, the two scene pictures and the doors of the main page (tools/build_cards.py),
# and the eight link pictures in the style of the header (docs/assets/links)
HEADER = re.compile(r"^((hero-banner|25-projects-connected|26-how-asrp-earns|27-founder-flow)(-mobile)?|(research|school|gms|art|media|tech|money|partners|company|hubs)|(region-[1-8]-[a-z]+|all-projects|launches-2027|links-ring)(-mobile)?)\.(en|ru)\.svg$")
FONTS = {THEME["fonts"]["sans"], THEME["fonts"]["mono"]}
VALUATION_ONLY = re.compile(r"^(valuation-(banchenko|bridge|crowdfunding|funding|scenarios|store|subsystems|tenders)(-mobile)?"
                            r"|money-engine|money-engine-full)\.(en|ru)\.svg$")
COLOR_ATTR = re.compile(r"\b(fill|stroke|stop-color|flood-color|lighting-color)\s*[=:]\s*['\"]?\s*([^'\";)}\s>]+(?:\([^)]*\))?)")
HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")
FONT_ATTR = re.compile(r"font-family\s*=\s*\"([^\"]*)\"|font-family\s*=\s*'([^']*)'|font-family\s*:\s*([^;}\"]+)")


# base colours the drawn pictures had before they moved to the theme canvas: background, panels, borders, secondary text, stage "in development"
EARLIER_BASE = {"#1b1547", "#0d1638", "#0a2140", "#141b4a", "#0b1430", "#0b1130", "#1a1445", "#2a1f66", "#2a1f5c", "#101a44", "#24306f", "#1e2a63",
                "#1b2560", "#31407a", "#2a2468", "#3b2f7a", "#c7d5ee", "#e8edf7", "#dbe4f7", "#94a3c8", "#8b9cc7", "#7c8db5", "#a78bfa", "#c4b5fd",
                "#8b7cf6", "#a99cf5", "#67e8f9"}
DRAWN_LINKS = re.compile(r"^(all-projects|launches-2027|links-ring)(-mobile)?\.(en|ru)\.svg$")


def markup_of(svg):
    svg = re.sub(r"<(title|desc)\b[^>]*>.*?</\1>", "", svg, flags=re.S)
    return re.sub(r">[^<]*<", "><", svg)


def figures():
    for d, _, files in os.walk(ASSETS):
        if {"interactive", "sections"} & set(os.path.relpath(d, ASSETS).split(os.sep)):      # the pictures of the ten sections are drawn like the doors
            continue
        for f in sorted(files):
            if f.endswith(".svg") and not VALUATION_ONLY.match(f) and not HEADER.match(f):
                yield os.path.join(d, f)


def markup(p):
    """Markup only: <title>, <desc> and text content may say anything; ids and url(#...) references are not colours."""
    with open(p, encoding="utf-8") as f:
        svg = f.read()
    svg = re.sub(r"<(title|desc)\b[^>]*>.*?</\1>", "", svg, flags=re.S)
    svg = re.sub(r">[^<]*<", "><", svg)
    return re.sub(r"(\bid=['\"][^'\"]*['\"]|url\(#[^)]*\)|href=['\"]#[^'\"]*['\"])", "", svg)


class ThemeTokens(unittest.TestCase):
    def test_colours_are_theme_colours(self):
        bad = set()
        for p in figures():
            m = markup(p)
            for attr, val in COLOR_ATTR.findall(m):
                v = val.strip().lower()
                if v in NAMED_OK or v == "":
                    continue
                if v not in ALLOWED:
                    bad.add("%s: %s=%s" % (os.path.relpath(p, ASSETS), attr, val))
            for h in HEX.findall(m):
                if h.lower() not in ALLOWED:
                    bad.add("%s: %s" % (os.path.relpath(p, ASSETS), h))
        self.assertEqual(sorted(bad)[:40], [], "%d off-theme colours" % len(bad))

    def test_fonts_are_the_theme_stack(self):
        bad = set()
        for p in figures():
            for a, b, c in FONT_ATTR.findall(markup(p)):
                f = html.unescape((a or b or c).strip())
                if f not in FONTS:
                    bad.add("%s: %s" % (os.path.relpath(p, ASSETS), f))
        self.assertEqual(sorted(bad)[:40], [], "%d off-theme font stacks" % len(bad))

    def test_drawn_pictures_stand_on_the_theme_canvas(self):
        bad, seen = set(), 0
        for d in ("cards", "sections", "links"):
            for f in sorted(os.listdir(os.path.join(ASSETS, d))):
                # a section or page header drawn with tools/build_header.py keeps the palette of the main cover, like hero-banner
                if not f.endswith(".svg") or (d == "links" and not DRAWN_LINKS.match(f)) or (d == "sections" and f.startswith("header-")):
                    continue
                seen += 1
                with open(os.path.join(ASSETS, d, f), encoding="utf-8") as fh:
                    svg = markup_of(fh.read())
                nav = True
                if nav:      # the lilac of the navigation tokens: only the stroke of an arrow or of a divider
                    svg = re.sub(r"(<path\b[^>]*\bstroke=['\"])%s(['\"])" % re.escape(NAV["arrow"]), r"\1none\2", svg, flags=re.I)
                for h in HEX.findall(svg):
                    if h.lower() in EARLIER_BASE:
                        bad.add("%s/%s: %s" % (d, f, h))
                for stops in re.findall(r"<linearGradient id='b'.*?</linearGradient>", svg, flags=re.S):
                    cs = [c.lower() for c in re.findall(r"stop-color='(#[0-9a-fA-F]{3,8})'", stops)]
                    if nav and cs != NAV["canvas"]:
                        bad.add("%s/%s: background %s is not the navigation canvas" % (d, f, cs))
                    for c in cs:
                        if not nav and c not in ALLOWED:
                            bad.add("%s/%s: background stop %s" % (d, f, c))
                for stops in re.findall(r"<radialGradient id='g'.*?</radialGradient>", svg, flags=re.S) if nav else ():
                    if set(c.lower() for c in re.findall(r"stop-color='(#[0-9a-fA-F]{3,8})'", stops)) != {NAV["glow"]}:
                        bad.add("%s/%s: glow is not the navigation glow" % (d, f))
        self.assertGreater(seen, 1000)
        self.assertEqual(sorted(bad)[:40], [], "%d colours off the theme canvas" % len(bad))

    def test_checked_set_is_not_empty(self):
        self.assertGreater(len(list(figures())), 200)


if __name__ == "__main__":
    unittest.main()
