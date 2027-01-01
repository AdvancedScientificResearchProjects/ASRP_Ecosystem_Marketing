"""Marketing claims stay in step with the vendored ASRP_All_Memory facts (tools/check_memory_sync.py)."""
import copy
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_memory_sync as sync  # noqa: E402


class MemorySyncTest(unittest.TestCase):
    def test_repository_is_in_sync(self):
        problems, summary = sync.run()
        self.assertEqual(problems, [], "\n".join(problems + summary))

    def _claims(self):
        return sync.load()[2]

    def test_unknown_fact_id_fails(self):
        claims = copy.deepcopy(self._claims())
        claims["claims"][0]["fact"] = "patrons.no-such-fact"
        problems, _ = sync.run(claims_override=claims)
        self.assertTrue(any("unknown fact id patrons.no-such-fact" in p for p in problems), problems)

    def test_external_no_fact_fails(self):
        claims = copy.deepcopy(self._claims())
        claims["claims"][0]["fact"] = "asrp.team-roles-stated"
        problems, _ = sync.run(claims_override=claims)
        self.assertTrue(any("external 'no'" in p for p in problems), problems)

    def test_missing_needle_fails(self):
        claims = copy.deepcopy(self._claims())
        claims["claims"][0]["pages"][0]["needle_en"] = "a sentence no page contains"
        problems, _ = sync.run(claims_override=claims)
        self.assertTrue(any("needle" in p for p in problems), problems)

    def test_missing_hub_needle_fails(self):
        claims = copy.deepcopy(self._claims())
        next(c for c in claims["claims"] if c.get("hub"))["hub"]["needle_ru"] = "фраза, которой нет"
        problems, _ = sync.run(claims_override=claims)
        self.assertTrue(any("hub needle" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
