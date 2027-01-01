import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_completion as m
class ExodusCompletion(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.rows={x["reference"]:x for x in cls.d["decisions"]};cls.controls={x["claim"]:x for x in cls.d["source_controls"]};cls.formal={x["theorem"]:x for x in cls.d["formal_mapping"]}
 def row(self,r):return self.rows["Exod."+r]
 def test_regeneration(self):
  self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d));self.assertEqual(m.REGISTRY.read_text(),m.dump(m.registry()))
 def test_full_coverage(self):self.assertEqual(len(self.rows),141)
 def test_native_greek_count(self):self.assertEqual(len(m.GREEK_ORDER),125)
 def test_unique_primary(self):self.assertEqual(len(set(filter(None,m.MAPPING.values()))),122)
 def test_absent(self):
  self.assertEqual(len(m.ABSENT),10)
  for r in m.ABSENT:self.assertEqual(self.row(r)["swete"]["status"],"ABSENT")
 def test_grouped(self):
  self.assertEqual(len(m.GROUPED),9)
  for r in m.GROUPED:self.assertEqual(self.row(r)["swete"]["status"],"GROUPED");self.assertTrue(self.row(r)["swete_group_references"])
 def test_supplemental(self):self.assertEqual({x["native_reference"] for x in self.d["alignment"]["supplemental_swete"]},{"38.20b","39.1b","39.40b"})
 def test_greek_order(self):self.assertEqual(m.GREEK_ORDER[:3],["39.1a","39.2","39.3"]);self.assertLess(m.GREEK_ORDER.index("40.32"),m.GREEK_ORDER.index("38.24"))
 def test_silver(self):
  self.assertEqual(603550//2,100*3000+1775);self.assertIn("one thousand seven hundred seventy-five",self.row("38.25")["candidate"])
 def test_socket_count(self):self.assertEqual(40+40+16+4,100);self.assertEqual(len(self.formal["socket_count_consistent_with_frame"]["source_references"]),5)
 def test_gold(self):self.assertIn("730",self.row("38.24")["basis_and_alternatives"]);self.assertIn("720",self.row("38.24")["basis_and_alternatives"])
 def test_bronze(self):self.assertIn("1500",self.row("38.29")["basis_and_alternatives"]);self.assertIn("2400",self.row("38.29")["basis_and_alternatives"])
 def test_court_variant(self):self.assertIn("one hundred fifty",self.row("38.15")["basis_and_alternatives"])
 def test_korah_variant(self):self.assertIn("Korah",self.row("38.1")["basis_and_alternatives"])
 def test_women_variant(self):self.assertIn("women serving",self.row("38.8")["candidate"]);self.assertIn("fasted",self.row("38.8")["basis_and_alternatives"])
 def test_geometry(self):self.assertIn("two and a half",self.row("37.1")["candidate"]);self.assertEqual(self.formal["cover_matches_ark_footprint"]["source_references"],["Exod.37.1","Exod.37.6"])
 def test_lamp(self):self.assertIn("seven lamps",self.row("37.23")["candidate"])
 def test_distinct_altars(self):self.assertEqual(self.formal["altars_different_footprints"]["source_references"],["Exod.37.25","Exod.38.1"])
 def test_inspection(self):self.assertIn("Moses saw all the work",self.row("39.43")["candidate"]);self.assertIn("claimed_completion_not_sufficient",self.formal)
 def test_completion(self):self.assertEqual(self.formal["completion_before_delivery"]["source_references"],["Exod.39.32","Exod.39.33"])
 def test_priesthood(self):self.assertIn("throughout their generations",self.row("40.15")["candidate"]);self.assertEqual(self.row("40.15")["status"],"O")
 def test_placement(self):self.assertIn("north",self.row("40.22")["candidate"]);self.assertIn("south",self.row("40.24")["candidate"]);self.assertIn("before the veil",self.row("40.26")["candidate"])
 def test_basin(self):self.assertIn("between the tent of meeting and the altar",self.row("40.30")["candidate"]);self.assertIn("hands and their feet",self.row("40.31")["candidate"])
 def test_presence(self):self.assertIn("unable to enter",self.row("40.35")["candidate"]);self.assertEqual(self.formal["visible_presence_not_entry_permission"]["source_references"],["Exod.40.34","Exod.40.35"])
 def test_departure(self):self.assertIn("would not set out",self.row("40.37")["candidate"]);self.assertEqual(self.formal["departure_requires_lift"]["source_references"],["Exod.40.36","Exod.40.37"])
 def test_public_sign(self):self.assertIn("all the house of Israel",self.row("40.38")["candidate"])
 def test_plan_pairs(self):self.assertEqual(len(self.d["plan_execution"]["pairs"]),33)
 def test_controls(self):self.assertEqual(len(self.controls),85)
 def test_nt(self):self.assertEqual(len(self.d["nt_reception_witnesses"]),18);self.assertTrue(any(e["target"]=="Heb 9:4" and "remain open" in e["scope"] for e in self.d["reception_edges"]))
 def test_formal(self):self.assertEqual(len(self.formal),55)
 def test_gate(self):self.assertEqual(self.d["release"],"BLOCKED");self.assertEqual(self.d["human_approved"],0);self.assertTrue(all(x["release"]=="BLOCKED" for x in self.rows.values()))
if __name__=="__main__":unittest.main()
