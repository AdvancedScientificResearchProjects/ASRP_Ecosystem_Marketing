#!/usr/bin/env python3
"""Build every phone variant of the repository's figures (NAME-mobile.LANG.svg + PNG twin).

Each module below draws the portrait twins of one group of desktop figures from the same data the
desktop generator uses; none of them touches a desktop file. Run after the desktop generators.

    python3 tools/gen_mobile_figures.py
"""
import importlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
MODULES = ["mobile_visuals", "mobile_valuation_visuals", "mobile_diagrams_a", "mobile_diagrams_b",
           "mobile_market_figs_a", "mobile_market_figs_b", "mobile_market_figs_c"]


def main():
    total = 0
    for name in MODULES:
        paths = importlib.import_module(name).build() or []
        print("%-28s %d files" % (name, len(paths)))
        total += len(paths)
    print("phone variants written:", total)


if __name__ == "__main__":
    main()
