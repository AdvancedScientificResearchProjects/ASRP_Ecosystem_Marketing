#!/usr/bin/env python3
"""Build the GitHub Pages artifact for the interactive money engine."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/assets/interactive/money-engine"
SITE = ROOT / "site"
DOCS_SITE = ROOT / "docs" / "money-engine"

def build_target(target: Path) -> None:
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for p in SOURCE.iterdir():
        dest = target / p.name
        if p.is_dir(): shutil.copytree(p, dest)
        else: shutil.copy2(p, dest)
    for name in ("money-engine-v2.en.svg", "money-engine-v2.ru.svg", "money-engine-v2.en.png", "money-engine-v2.ru.png", "money-engine-financial.en.svg", "money-engine-financial.ru.svg", "money-engine-financial.en.png", "money-engine-financial.ru.png"): 
        src = ROOT / "docs/assets/infographics" / name
        if src.exists(): shutil.copy2(src, target / name)
    (target / ".nojekyll").write_text("", encoding="utf-8")

build_target(SITE)
build_target(DOCS_SITE)
print(f"GitHub Pages sites built: {SITE} and {DOCS_SITE}")
