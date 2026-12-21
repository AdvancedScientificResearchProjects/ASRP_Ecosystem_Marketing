#!/usr/bin/env python3
"""Render every figure of docs/assets to PNG for a visual review (not part of the build).

    python3 tools/render_review.py OUT_DIR [FILTER ...]

For each figure family (one base name: desktop + phone, EN + RU) it writes, under OUT_DIR/<folder>/<family>/:
  desktop-en.png / desktop-ru.png  the desktop SVG at 1012 px wide, the README column width at a 1280 px window;
  phone-en-NN.png / phone-ru-NN.png the phone SVG at 390 CSS px (drawn at 2x, as on a phone screen),
                                     cut into tiles of at most 1400 px so a tall figure stays legible;
  frames.png                        the desktop EN figure on a light (#ffffff) and a dark (#0d1117) GitHub page,
                                     to check edges and contrast against both page themes.
FILTER limits the run to families whose path contains one of the strings. Needs rsvg-convert and magick.
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "assets"
DESKTOP_W, PHONE_W, TILE_H = 1012, 390, 1400


def family_key(p: Path) -> str:
    base = re.sub(r"\.(en|ru)\.svg$", "", p.name).replace(".svg", "").replace("-mobile", "")
    return f"{p.parent.relative_to(ASSETS).as_posix()}/{base}"


def run(*cmd: str) -> None:
    subprocess.run(cmd, check=True, capture_output=True)


def render(svg: Path, width: int, out: Path) -> None:
    run("rsvg-convert", "-w", str(width), str(svg), "-o", str(out))


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out_root = Path(sys.argv[1]).resolve()
    filters = sys.argv[2:]
    fams: dict[str, list[Path]] = defaultdict(list)
    for svg in sorted(ASSETS.rglob("*.svg")):
        if "interactive" in svg.parts:
            continue
        fams[family_key(svg)].append(svg)
    for key, files in fams.items():
        if filters and not any(f in key for f in filters):
            continue
        d = out_root / key
        d.mkdir(parents=True, exist_ok=True)
        for old in d.glob("*.png"):
            old.unlink()
        for svg in files:
            lang = "ru" if ".ru." in svg.name else "en"
            if "-mobile" in svg.name:
                full = d / f"_phone-{lang}.png"
                render(svg, PHONE_W * 2, full)
                run("magick", str(full), "-crop", f"x{TILE_H * 2}", "+repage",
                    "-scene", "1", str(d / f"phone-{lang}-%02d.png"))
                full.unlink()
            elif svg.parent.name == "icons":
                render(svg, 256, d / "icon.png")
            else:
                render(svg, DESKTOP_W, d / f"desktop-{lang}.png")
        src = d / "desktop-en.png"
        if src.exists():
            run("magick", "(", str(src), "-resize", "600x", "-bordercolor", "#ffffff", "-border", "24", ")",
                "(", str(src), "-resize", "600x", "-bordercolor", "#0d1117", "-border", "24", ")",
                "+append", str(d / "frames.png"))
        print(key, len(list(d.glob("*.png"))))


if __name__ == "__main__":
    main()
