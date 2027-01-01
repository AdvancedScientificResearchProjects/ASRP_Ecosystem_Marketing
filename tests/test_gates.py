"""Regression test for the section transition cards."""
import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
# the cards are measured with Pillow and a font of macOS, as the section pictures are; elsewhere the comparison is skipped
# and the drawing modules, which need Pillow, are not even imported
CAN_DRAW = bool(importlib.util.find_spec("PIL")) and os.path.exists("/System/Library/Fonts/Helvetica.ttc")
if CAN_DRAW:
    import nav
    import sections_art


@unittest.skipUnless(CAN_DRAW, "needs Pillow and the macOS font")
class HeaderCards(unittest.TestCase):
    def test_cards_follow_headers_in_both_layouts(self):
        assets = ROOT / "docs/assets/sections"
        with tempfile.TemporaryDirectory() as temp, patch.object(sections_art, "OUT", Path(temp)), patch.object(sections_art, "small_png"):
            for key in nav.ORDER:
                if not nav.P[key].get("header"):
                    continue
                for lang in ("ru", "en"):
                    nav.gate(key, lang)
                    for suffix in ("", "-mobile"):
                        filename = f"gate-{key}{suffix}.{lang}.svg"
                        with self.subTest(filename=filename):
                            text = (Path(temp) / filename).read_text(encoding="utf-8")
                            self.assertEqual((assets / filename).read_text(encoding="utf-8"), text)
                            svg = ET.fromstring(text)
                            self.assertIn("prefers-reduced-motion", text)
                            self.assertIn(nav.P[key]["t"][lang == "en"], "".join(svg.find("{*}title").itertext()))
                            self.assertNotIn("data-project=", text)
                            ids = [el.get("id") for el in svg.iter() if el.get("id")]
                            self.assertEqual(len(ids), len(set(ids)))
                            for el in svg.iter():
                                for attr, value in el.attrib.items():
                                    if attr.endswith("href"):
                                        self.assertTrue(value.startswith("#"))
                                        self.assertIn(value[1:], ids)
                                    if value.startswith("url(#"):
                                        self.assertIn(value[5:-1], ids)
