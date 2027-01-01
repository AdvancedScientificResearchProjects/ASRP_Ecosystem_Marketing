"""The ecosystem map (metadata.yaml -> README block, llms.txt, JSON-LD) is generated and committed."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_ecosystem as be  # noqa: E402


class EcosystemMap(unittest.TestCase):
    def test_generated_files_are_current(self):
        for p, content in be.outputs().items():
            self.assertTrue(p.exists(), p)
            self.assertEqual(p.read_text(encoding="utf-8"), content,
                             f"{p.name} is stale: run python3 tools/build_ecosystem.py")

    def test_closed_repo_is_invisible(self):
        meta = be.load_yaml(ROOT / "metadata.yaml")
        eco = copy.deepcopy(meta["ecosystem"])
        eco["hubs"][0]["public"] = False
        name = eco["hubs"][0]["repo"]
        for lang in ("en", "ru"):
            self.assertNotIn(name, be.readme_block(eco, lang))
            self.assertNotIn(name, be.page_block(eco, lang))
        self.assertNotIn(name, be.llms_txt(meta, eco))
        self.assertNotIn(name, be.jsonld(meta, eco))

    def test_no_sensitive_modules(self):
        text = (ROOT / "metadata.yaml").read_text(encoding="utf-8")
        eco_part = text[text.index("\necosystem:"):]
        self.assertNotIn("_Sensitive", eco_part.replace("*_Sensitive", ""))
        for p in be.outputs():
            if p.name != "README.md" and p.name != "README.ru.md":
                self.assertNotIn("_Sensitive", p.read_text(encoding="utf-8"))

    def test_jsonld_parses(self):
        doc = json.loads((ROOT / "docs/data/ecosystem.jsonld").read_text(encoding="utf-8"))
        self.assertEqual(doc["@context"], "https://schema.org")
        graph = doc["@graph"]
        self.assertGreaterEqual(len(graph), 14)
        org = [n for n in graph if n["@type"] == "Organization"][0]
        self.assertEqual(org["@id"], "https://ror.org/03v7hjb52")

    def test_llms_and_studies(self):
        meta = be.load_yaml(ROOT / "metadata.yaml")
        first = (ROOT / "llms.txt").read_text(encoding="utf-8").splitlines()[0]
        self.assertNotEqual(first, "# " + meta["id"])
        for s in meta["ecosystem"]["studies"]:
            self.assertTrue(s.get("hub_page"), s["repo"])


if __name__ == "__main__":
    unittest.main()
