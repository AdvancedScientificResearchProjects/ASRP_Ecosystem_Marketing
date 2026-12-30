#!/usr/bin/env python3
"""Offer the phone variant of a figure wherever a page shows the desktop one.

A figure `NAME.en.svg` may have a portrait twin `NAME-mobile.en.svg` drawn for a narrow
screen. GitHub keeps `<picture>` with `<source media="(max-width: 600px)">`, so a page can
show the twin on a phone and the original everywhere else; `width="100%"` lets both grow and shrink with the column. This script rewrites

    ![alt](path/NAME.en.svg)            and            <img src="path/NAME.en.svg" ...>

into

    <picture><source media="(max-width: 600px)" srcset="path/NAME-mobile.en.svg"><img src="path/NAME.en.svg" width="100%" alt="alt"></picture>

only where the twin exists. It is idempotent and never touches docs/VALUATION*.md.

Usage:  python3 tools/mobile_pictures.py            rewrite all reader-facing pages
        python3 tools/mobile_pictures.py --check    exit 1 if a page would change or a twin is missing on disk
`to_picture(text, md_path)` is importable for page generators.

The main page (README.md, README.ru.md) is a short hub, so it gets no folded descriptions.  Instead `hub_problems()` requires that
every figure of the hub is shown again on a page the hub links to, and that page carries the description.

Text equivalent of a figure (every reader-facing page except the two VALUATION pages and docs/qa; figures inside table cells,
list items, quotes or indented lines are skipped, because a block-level <details> would break them).  GitHub shows an SVG through
<img>, so the SVG's own <desc> never reaches a screen reader.  `add_descriptions(text, md_path)` puts the desktop SVG's <desc>
(in the language of the figure file) under each embedded figure in a folded block

    <details><summary>Figure description</summary>        (RU: Описание рисунка)

    text of the <desc>

    </details>

and skips a figure whose <desc> is absent or no longer than its alt.  It removes any block it wrote earlier before it writes
again, so a re-run never duplicates; `--check` fails when a block is missing, stale or surplus.  Text is escaped for Markdown
(`$`, `*`, `_` ... get a backslash, `<`, `>`, `&` become entities); `unescape_text()` reverses that.
Pictures without a <source> (decorative icons, alt="") have no phone twin and are left as they are.
"""
from pathlib import Path
import html, re, sys

ROOT = Path(__file__).resolve().parents[1]
MEDIA = '(max-width: 600px)'
HUB = {'README.md', 'README.ru.md'}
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


def full_width(line):
    """Give the <img> of a two-variant <picture> width="100%"; icons (no <source>) keep their size."""
    def one(m):
        tag = re.sub(r'\s(?:width|height)="[^"]*"', '', m.group(2))
        return m.group(1) + re.sub(r'(\ssrc="[^"]*")', r'\1 width="100%"', tag, count=1)
    return re.sub(r'(<picture><source\b[^>]*>)(<img\b[^>]*>)', one, line)


def to_picture(text, md_path):
    """Return text with eligible images wrapped in <picture>."""
    md_path = Path(md_path)
    out = []
    in_picture = False
    for line in text.split('\n'):
        if '<picture' in line:
            in_picture = '</picture>' not in line
            out.append(full_width(line))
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
                    f'<img src="{src}" width="100%" alt="{html.escape(alt, quote=True)}"></picture>')

        def html_sub(m):
            src = m.group(1)
            if not has_twin(src, md_path):
                return m.group(0)
            return f'<picture><source media="{MEDIA}" srcset="{twin(src)}">{m.group(0)}</picture>'

        line = MD_IMG.sub(md_sub, line)
        if '<picture' not in line:
            line = HTML_IMG.sub(html_sub, line)
        out.append(full_width(line))
    return '\n'.join(out)


DESC_SUMMARY = {'en': 'Figure description', 'ru': 'Описание рисунка'}
DESC_BLOCK = re.compile(r'\n\n<details><summary>(?:Figure description|Описание рисунка)</summary>\n\n.*?\n\n</details>', re.S)
FIG_LINE = re.compile(r'(?m)^(?![ \t|>-])(?![^\n]*assets/icons/)(?=.*(?:<img\b[^>]*\bsrc="[^"]+\.svg"|!\[[^\]]*\]\([^)\s]+\.svg\))).*$')
MD_ESCAPE = re.compile(r'([\\`*_\[\]$~|])')


def described(md_path):
    """True for the pages that get figure descriptions: all reader-facing pages except the hub (the VALUATION pages stay frozen)."""
    rel = Path(md_path).resolve().relative_to(ROOT).as_posix()
    return rel not in FROZEN and rel not in HUB and not rel.startswith('docs/qa/')


def svg_desc(svg_path):
    """The text of the figure's <desc> (entities decoded, white space collapsed); '' when there is none."""
    m = re.search(r'<desc\b[^>]*>(.*?)</desc>', Path(svg_path).read_text(encoding='utf-8'), re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))).strip() if m else ''


def escape_text(s):
    return MD_ESCAPE.sub(r'\\\1', html.escape(s, quote=False))


def unescape_text(s):
    return html.unescape(re.sub(r'\\([\\`*_\[\]$~|])', r'\1', s))


def figure_of(line):
    """(desktop svg src, alt) of the figure on a page line."""
    m = re.search(r'<img\b[^>]*\bsrc="([^"]+\.svg)"', line)
    if m:
        a = re.search(r'\balt="([^"]*)"', line)
        return m.group(1), html.unescape(a.group(1)) if a else ''
    m = MD_IMG.search(line)
    return m.group(2), m.group(1)


def description_block(src, alt, md_path):
    """The folded block for one figure, or '' when its <desc> is missing or not longer than the alt."""
    svg = Path(md_path).parent / src
    if '/links/' in src:      # the table right below says every link in words
        return ''
    desc = svg_desc(svg) if svg.is_file() else ''
    if not desc or len(desc) <= len(alt):
        return ''
    lang = 'ru' if re.search(r'\.ru\.svg$', src) else 'en'
    return f'\n\n<details><summary>{DESC_SUMMARY[lang]}</summary>\n\n{escape_text(desc)}\n\n</details>'


def add_descriptions(text, md_path):
    """Return text with a description block under each figure (idempotent)."""
    if not described(md_path):
        return text
    text = DESC_BLOCK.sub('', text)
    return FIG_LINE.sub(lambda m: m.group(0) + description_block(*figure_of(m.group(0)), md_path), text)


def pages():
    out = [ROOT / 'README.md', ROOT / 'README.ru.md'] + sorted((ROOT / 'docs').rglob('*.md'))
    return [p for p in out if '/qa/' not in p.as_posix() and p.relative_to(ROOT).as_posix() not in FROZEN]


def missing_sources(text, md_path):
    return [s for s in re.findall(r'<source\b[^>]*\bsrcset="([^"]+)"', text)
            if not s.startswith('http') and not (md_path.parent / s).is_file()]


def hub_problems():
    """Figures of the main page that no described page linked from it shows with a description."""
    bad = []
    for name in sorted(HUB):
        text = (ROOT / name).read_text(encoding='utf-8')
        linked = [ROOT / x for x in sorted(set(re.findall(r'\]\((docs/[\w./-]+\.md)', text)))]
        bodies = [p.read_text(encoding='utf-8') for p in linked if p.is_file() and described(p)]
        for line in FIG_LINE.findall(text):
            if '/cards/' in figure_of(line)[0]:      # a picture door: a link, and its alt names the section it opens
                continue
            base = figure_of(line)[0].rsplit('/', 1)[-1]
            if not any(re.search(re.escape(base) + r'"[^\n]*\n\n<details><summary>(?:Figure description|Описание рисунка)', b) for b in bodies):
                bad.append(f'{name}: no linked page describes {base}')
    return bad


def main():
    check = '--check' in sys.argv
    changed, missing = [], []
    for p in pages():
        old = p.read_text(encoding='utf-8')
        new = add_descriptions(to_picture(old, p), p)
        missing += [f'{p.relative_to(ROOT)}: {s}' for s in missing_sources(new, p)]
        if new != old:
            changed.append(p.relative_to(ROOT).as_posix())
            if not check:
                p.write_text(new, encoding='utf-8')
    for m in missing:
        print('MISSING phone variant file:', m)
    orphans = hub_problems()
    for o in orphans:
        print('HUB FIGURE WITHOUT A DESCRIPTION:', o)
    print(f"pages {'needing change' if check else 'changed'}: {len(changed)}; missing files: {len(missing)}")
    if missing or orphans or (check and changed):
        for c in changed:
            print('  ', c)
        sys.exit(1)


if __name__ == '__main__':
    main()
