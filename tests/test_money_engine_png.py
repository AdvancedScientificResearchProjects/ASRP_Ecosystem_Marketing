"""tools/money_engine_v2.py without rsvg-convert (the Pages runner): keep a current PNG, never publish an old one."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import money_engine_v2 as me  # noqa: E402


class PngWithoutRenderer(unittest.TestCase):
    def run_in(self, change=lambda info: None, figure=None):
        with tempfile.TemporaryDirectory() as d:
            info = Path(d)
            for f in me.INFO.glob("money-engine-v2*"):
                shutil.copy2(f, info)
            change(info)
            before = {f.name: f.read_bytes() for f in info.iterdir()}
            try:
                with mock.patch.object(me, "INFO", info), mock.patch("shutil.which", return_value=None), \
                        mock.patch.object(me, "svg_fallback", figure or me.svg_fallback):
                    me.write_static_svgs()
            finally:
                self.assertEqual(before, {f.name: f.read_bytes() for f in info.iterdir()})

    def test_committed_png_files_match_the_record(self):
        self.run_in()

    def test_changed_figure_stops_the_build(self):
        with self.assertRaises(SystemExit):
            self.run_in(figure=lambda lang, phone: "<svg/>")

    def test_wrong_png_stops_the_build(self):
        for change in (lambda i: (i / "money-engine-v2.ru.png").unlink(),
                       lambda i: (i / "money-engine-v2.en.png").write_bytes(b""),
                       lambda i: shutil.copy2(i / "money-engine-v2.ru.png", i / "money-engine-v2.en.png"),
                       lambda i: (i / "money-engine-v2.sha256.json").unlink()):
            with self.subTest(), self.assertRaises(SystemExit):
                self.run_in(change)

    def test_new_svg_with_old_png_stops_the_build(self):
        def commit_only_svg(info):
            (info / "money-engine-v2.en.svg").write_text("<svg/>", encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.run_in(commit_only_svg, lambda lang, phone: "<svg/>")


class MoneyDiagramLayout(unittest.TestCase):
    def test_separate_baselines_and_matching_png_canvas(self):
        import struct
        from xml.etree import ElementTree as ET

        for stem in ("money-engine", "money-engine-full"):
            for lang in ("ru", "en"):
                path = me.INFO / f"{stem}.{lang}.svg"
                root = ET.parse(path).getroot()
                width, height = map(int, root.attrib["viewBox"].split()[2:])
                png = path.with_suffix(".png").read_bytes()
                pw, ph = struct.unpack(">II", png[16:24])
                self.assertLessEqual(abs(pw * height - ph * width), width, path)
                columns = {}
                for label in root.findall(".//{*}text"):
                    x, y = (float(label.get(k)) for k in ("x", "y"))
                    self.assertTrue(0 < x < width and 0 < y < height, (path, label.text))
                    column = columns.setdefault((x, label.get("text-anchor")), [])
                    for prev in column:
                        self.assertGreaterEqual(abs(y - prev), 16, (path, label.text))
                    column.append(y)
                self.assertGreater(len(root.findall(".//{*}text")), 60)


if __name__ == "__main__":
    unittest.main()
