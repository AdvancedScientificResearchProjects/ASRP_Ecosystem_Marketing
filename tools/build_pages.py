#!/usr/bin/env python3
"""Build the GitHub Pages artifact for the interactive money engine."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/assets/interactive/money-engine"
SITE = ROOT / "site"
if SITE.exists():
    shutil.rmtree(SITE)
SITE.mkdir(parents=True)
for p in SOURCE.iterdir():
    target = SITE / p.name
    if p.is_dir(): shutil.copytree(p, target)
    else: shutil.copy2(p, target)
for name in ("money-engine-v2.en.svg", "money-engine-v2.ru.svg", "money-engine-v2.en.png", "money-engine-v2.ru.png"):
    src = ROOT / "docs/assets/infographics" / name
    if src.exists(): shutil.copy2(src, SITE / name)
(SITE / ".nojekyll").write_text("", encoding="utf-8")
print(f"GitHub Pages site built: {SITE}")
