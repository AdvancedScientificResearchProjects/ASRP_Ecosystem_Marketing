"""tools/money_engine_v2.py without rsvg-convert (the Pages runner): keep a current PNG, never publish an old one."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import money_engine_v2 as me  # noqa: E402


class PngWithoutRenderer(unittest.TestCase):
    def run_in(self, change):
        with tempfile.TemporaryDirectory() as d:
            info = Path(d)
            for lang in ("en", "ru"):
                for phone in (False, True):
                    p = info / ("money-engine-v2%s.%s.svg" % ("-mobile" if phone else "", lang))
                    p.write_text(me.svg_fallback(lang, phone), encoding="utf-8")
                    p.with_suffix(".png").write_bytes(b"png")
            change(info)
            with mock.patch.object(me, "INFO", info), mock.patch("shutil.which", return_value=None):
                me.write_static_svgs()
            self.assertEqual({p.read_bytes() for p in info.glob("*.png")}, {b"png"})

    def test_current_png_is_kept(self):
        self.run_in(lambda info: None)

    def test_changed_figure_stops_the_build(self):
        with self.assertRaises(SystemExit):
            self.run_in(lambda info: (info / "money-engine-v2.en.svg").write_text("<svg/>", encoding="utf-8"))

    def test_missing_png_stops_the_build(self):
        with self.assertRaises(SystemExit):
            self.run_in(lambda info: (info / "money-engine-v2.ru.png").unlink())


if __name__ == "__main__":
    unittest.main()
