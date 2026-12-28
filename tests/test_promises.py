import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs,promises
class TestPromises(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.d=promises.make()
    def test_receipt(self):
        self.assertEqual(self.d,jcs.read("evidence/promise-structure-receipt.json"))
        self.assertEqual(self.d["counts"],{"hebrew_selected_verses":224,"old_greek_selected_verses":264,"greek_nt_selected_verses":385,"nodes":10,"relations":15})
    def test_messianic_has_both_incoming_hebrew_foundations(self):
        e={x["from"] for x in self.d["relations"] if x["to"]=="messianic"}
        self.assertEqual(e,{"abraham","david"})
    def test_structural_and_unresolved_constraints_retained(self):
        order=self.d["dependency_order"]
        self.assertLess(order.index("life"),order.index("kingdom"))
        self.assertLess(order.index("abraham"),order.index("receipt"))
        self.assertLess(order.index("david"),order.index("restoration"))
        self.assertTrue(any("intermediate awareness" in s for s in self.d["unresolved"]))
        self.assertIn("no publication approval",self.d["status"])
