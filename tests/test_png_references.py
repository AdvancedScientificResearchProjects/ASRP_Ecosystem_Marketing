"""Published Markdown PNG links must resolve without optional render previews."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


class PublishedPngReferences(unittest.TestCase):
    def test_local_png_references_exist(self):
        problems = []
        for page in ROOT.rglob('*.md'):
            if '.git' in page.parts or 'node_modules' in page.parts or 'archive' in page.relative_to(ROOT).parts:
                continue
            text = page.read_text(encoding='utf-8')
            links = re.findall(r'(?:\]\(|(?:src|href)=["\'])([^\s)"\']+\.png)(?:[\s)"\'])', text)
            for url in links:
                if url.startswith(('http:', 'https:', '/')):
                    continue
                target = (page.parent / unquote(url)).resolve()
                if not target.is_file():
                    problems.append(f'{page.relative_to(ROOT)}: {url}')
        self.assertEqual(problems, [])
