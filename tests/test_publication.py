"""Regression checks for claims and financial routes in the bilingual publication."""
from collections import Counter
from pathlib import Path
from decimal import Decimal
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MARK = re.compile(r"<!--\s*(/?)claim:([^\s>]+)\s*-->")


def verify_marks(text, known):
    stack, seen = [], Counter()
    for m in MARK.finditer(text):
        closing, names = m.groups()
        if closing:
            if not stack or stack[-1][0] != names:
                raise ValueError(f"unexpected /claim:{names}")
            _, start = stack.pop()
            if not text[start:m.start()].strip():
                raise ValueError(f"empty claim:{names}")
        else:
            for name in names.split(","):
                if name not in known:
                    raise ValueError(f"unknown claim:{name}")
                seen[name] += 1
            stack.append((names, m.end()))
    if stack:
        raise ValueError(f"missing /claim:{stack[-1][0]}")
    return seen


class PublicationTests(unittest.TestCase):
    def test_evidence_marks_match_the_registry_and_close_in_order(self):
        records = (ROOT / "knowledge/grounds.yaml").read_text(encoding="utf-8")
        known = set(re.findall(r"^- id: (\S+)", records, re.M))
        self.assertTrue(known)
        pages = {}
        for folder in ["docs", "graph", "whitepaper"]:
            for p in (ROOT / folder).rglob("*.md"):
                with self.subTest(page=str(p.relative_to(ROOT))):
                    pages[p] = verify_marks(p.read_text(encoding="utf-8"), known)
        for p, marks in pages.items():
            if p.name.endswith(".ru.md") or not marks:
                continue
            other = p.with_suffix(".ru.md")
            if other in pages:
                self.assertEqual(marks, pages[other], p.name)

    def test_evidence_marks_reject_an_orphan_and_crossing_ranges(self):
        a, b = "<!-- claim:a -->", "<!-- claim:b -->"
        end = lambda t: t.replace("claim:", "/claim:")
        for s in (end(a), a, a + b + "text" + end(a) + end(b), a + end(a), b + "text" + end(b)):
            with self.subTest(markup=s), self.assertRaises(ValueError):
                verify_marks(s, {"a", "b"} if s != b + "text" + end(b) else {"a"})

    def test_first_year_figures_stay_with_their_own_loops(self):
        for lang in (".ru", ""):
            read = lambda path: (ROOT / "docs" / (path + lang + ".md")).read_text(encoding="utf-8")
            page = read("sections/HOW_ASRP_EARNS")
            source = read("MONEY_ENGINE_TZ")
            anchor = "2-сводка-всех-потоков-денег" if lang else "2-summary-of-all-money-flows"
            self.assertIn(f"(../MONEY_ENGINE_TZ{lang}.md#{anchor})", page)
            body = page.split("#" + anchor + ")", 1)[1].split("\n## ", 1)[0]
            loops = re.findall(r"^(\d+)\. \*\*(.+)$", body, re.M)
            self.assertEqual([str(n) for n in range(1, 9)], [n for n, _ in loops])
            summary = re.findall(
                r"^- \*\*(\d+) · .*?(?:Год|Year)-1 EV:\* (≤?)\$([\d.,–]+) *(тыс|млн|K|M)",
                source, re.M,
            )
            self.assertEqual(len(summary), len(loops))
            for (number, line), (row, bound, amount, unit) in zip(loops, summary):
                with self.subTest(language=lang, loop=number):
                    self.assertEqual(number, row)
                    values = amount.replace(",", ".").split("–")
                    if unit in {"тыс", "K"} and not lang:
                        values = [f"{int(Decimal(v) * 1000):,}" for v in values]
                    elif lang:
                        values = [v.replace(".", ",") for v in values]
                    amount_text = "–".join(values)
                    if lang:
                        self.assertIn(amount_text + " " + unit, line)
                    else:
                        self.assertIn("USD " + amount_text + (" million" if unit == "M" else ""), line)
                    if bound:
                        self.assertIn("до " if lang else "up to ", line)
            self.assertIn("согласия" if lang else "consent", loops[3][1])
            self.assertIn("оборонный субконтракт ASRP" if lang else "defence subcontract for ASRP", loops[4][1])
            self.assertIn("1–10 млн" if lang else "USD 1–10 million", loops[4][1])

    def test_earnings_figures_follow_the_examples_in_both_languages(self):
        for ext, lang in ((".ru", "ru"), ("", "en")):
            page = (ROOT / "docs/sections" / f"HOW_ASRP_EARNS{ext}.md").read_text(encoding="utf-8")
            figures = ["26-how-asrp-earns", "story-earn", "21-eight-contours",
                       "04-uap-funnel", "27-founder-flow", "06-funding-stack-2026q4"]
            pictures = re.findall(r"<picture>.*?</picture>", page, re.S)
            for fig in figures:
                with self.subTest(figure=fig, lang=lang):
                    matches = [tag for tag in pictures if f"/{fig}.{lang}.svg" in tag]
                    self.assertEqual(len(matches), 1)
                    self.assertIn(f"/{fig}-mobile.{lang}.svg", matches[0])
            self.assertLess(page.index("10.15761/JBN.1000134"), page.index("story-earn-"))
            self.assertLess(page.index("story-earn-"), page.index("21-eight-contours-"))
            self.assertIn("80 %" if ext else "80%", page.split("story-earn-")[0])

    def test_engineering_work_has_no_obsolete_payment_denials(self):
        for ext in (".ru", ""):
            for name in ("sections/HOW_ASRP_EARNS", "CONTRACT_ENGINEERING", "MONEY_WHEEL",
                         "AT_A_GLANCE", "FUNDING", "TRACK_RECORD"):
                page = (ROOT / "docs" / f"{name}{ext}.md").read_text(encoding="utf-8")
                with self.subTest(page=name, lang=ext):
                    self.assertNotRegex(page.lower(), r"банковского подтверждения оплаты|нет банковских подтверждений|bank confirmation of payment|not bank-confirmed")
                    if name == "sections/HOW_ASRP_EARNS":
                        self.assertIn("41 666,67" if ext else "41,666.67", page)
                        self.assertIn("21 000 евро" if ext else "EUR 21,000", page)
                        self.assertIn(f"(../CONTRACT_ENGINEERING{ext}.md)", page)
