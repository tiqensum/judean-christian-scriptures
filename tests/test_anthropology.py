import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs,anthropology
class TestAnthropology(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.d=anthropology.make()
    def test_reproducible_study(self):
        self.assertEqual(self.d,jcs.read("evidence/anthropology-study-receipt.json"))
        self.assertEqual(self.d["counts"],{"hebrew_selected_verses":98,"greek_selected_verses":299,"old_greek_rows":5,"claims":15})
    def test_difficult_cases_retained(self):
        rows={x["id"]:x for x in self.d["claims"]}
        for claim in ["C11","C12","C13","C14","C15"]:
            self.assertEqual(rows[claim]["status"],"bounded_open")
        self.assertIn("1Sam.28.15",rows["C11"]["refs"])
        self.assertIn("03.23.43",rows["C13"]["refs"])
        self.assertIn("27.20.10",rows["C15"]["refs"])
    def test_today_probe(self):
        self.assertEqual(self.d["today_probe"]["amen_and_say_and_today"],["02.14.30","03.23.43"])
        self.assertEqual(self.d["today_probe"]["deuteronomy_controls"],4)
    def test_no_approval_bypass(self):
        self.assertIn("no publication approval",self.d["status"])
        self.assertEqual(len(jcs.release_errors(jcs.validate())),1173)
