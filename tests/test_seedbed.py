import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs,seedbed
class TestSeedbed(unittest.TestCase):
    def test_reproducible(self):
        d=seedbed.make()
        self.assertEqual(d,jcs.read("evidence/genesis-nephesh-seedbed.json"))
        self.assertEqual(len(d["nephesh_token_occurrences"]),43)
        self.assertEqual(len(d["pair_occurrences"]),10)
    def test_departure_countercase_retained(self):
        d=seedbed.make()
        self.assertTrue(any(x["verse"]=="Gen.35.18" and x["contextual_group"]=="death_departure" for x in d["nephesh_token_occurrences"]))
    def test_clause_and_reception_scope(self):
        d=seedbed.make()
        self.assertEqual(d["result_clause_tokens"][-2]["lemma"],"l/5315")
        self.assertIn("adapted quotation",d["reception"]["relationship"])
        self.assertIn("pending",d["state"])
