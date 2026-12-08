#!/usr/bin/env python3
"""Offer the phone variant of a figure wherever a page shows the desktop one.

A figure `NAME.en.svg` may have a portrait twin `NAME-mobile.en.svg` drawn for a narrow
screen. GitHub keeps `<picture>` with `<source media="(max-width: 600px)">`, so a page can
show the twin on a phone and the original everywhere else. This script rewrites

    ![alt](path/NAME.en.svg)            and            <img src="path/NAME.en.svg" ...>

into

    <picture><source media="(max-width: 600px)" srcset="path/NAME-mobile.en.svg"><img src="path/NAME.en.svg" alt="alt"></picture>

only where the twin exists. It is idempotent and never touches docs/VALUATION*.md.

Usage:  python3 tools/mobile_pictures.py            rewrite all reader-facing pages
        python3 tools/mobile_pictures.py --check    exit 1 if a page would change or a twin is missing on disk
`to_picture(text, md_path)` is importable for page generators.
"""
from pathlib import Path
import html, re, sys

ROOT = Path(__file__).resolve().parents[1]
MEDIA = '(max-width: 600px)'
FROZEN = {'docs/VALUATION.md', 'docs/VALUATION.ru.md'}

MD_IMG = re.compile(r'!\[([^\]]*)\]\(([^)\s]+\.svg)\)')
HTML_IMG = re.compile(r'<img\b[^>]*?\bsrc="([^"]+\.svg)"[^>]*>')


def twin(src):
    m = re.match(r'(.*?)(\.(?:en|ru))?\.svg$', src)
    return f"{m.group(1)}-mobile{m.group(2) or ''}.svg"


def has_twin(src, md_path):
    if src.startswith(('http:', 'https:')) or '-mobile' in src:
        return False
    return (md_path.parent / twin(src)).is_file()


def to_picture(text, md_path):
    """Return text with eligible images wrapped in <picture>."""
    md_path = Path(md_path)
    out = []
    in_picture = False
    for line in text.split('\n'):
        if '<picture' in line:
            in_picture = '</picture>' not in line
            out.append(line)
            continue
        if in_picture:
            if '</picture>' in line:
                in_picture = False
            out.append(line)
            continue

        def md_sub(m):
            alt, src = m.group(1), m.group(2)
            if not has_twin(src, md_path):
                return m.group(0)
            return (f'<picture><source media="{MEDIA}" srcset="{twin(src)}">'
                    f'<img src="{src}" alt="{html.escape(alt, quote=True)}"></picture>')

        def html_sub(m):
            src = m.group(1)
            if not has_twin(src, md_path):
                return m.group(0)
            return f'<picture><source media="{MEDIA}" srcset="{twin(src)}">{m.group(0)}</picture>'

        line = MD_IMG.sub(md_sub, line)
        if '<picture' not in line:
            line = HTML_IMG.sub(html_sub, line)
        out.append(line)
    return '\n'.join(out)


def pages():
    out = [ROOT / 'README.md', ROOT / 'README.ru.md'] + sorted((ROOT / 'docs').rglob('*.md'))
    return [p for p in out if '/qa/' not in p.as_posix() and p.relative_to(ROOT).as_posix() not in FROZEN]


def missing_sources(text, md_path):
    return [s for s in re.findall(r'<source\b[^>]*\bsrcset="([^"]+)"', text)
            if not s.startswith('http') and not (md_path.parent / s).is_file()]


def main():
    check = '--check' in sys.argv
    changed, missing = [], []
    for p in pages():
        old = p.read_text(encoding='utf-8')
        new = to_picture(old, p)
        missing += [f'{p.relative_to(ROOT)}: {s}' for s in missing_sources(new, p)]
        if new != old:
            changed.append(p.relative_to(ROOT).as_posix())
            if not check:
                p.write_text(new, encoding='utf-8')
    for m in missing:
        print('MISSING phone variant file:', m)
    print(f"pages {'needing change' if check else 'changed'}: {len(changed)}; missing files: {len(missing)}")
    if missing or (check and changed):
        for c in changed:
            print('  ', c)
        sys.exit(1)


if __name__ == '__main__':
    main()
