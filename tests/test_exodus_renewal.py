import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_renewal as m
class ExodusRenewal(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate()
  cls.rows={row["reference"]:row for row in cls.d["decisions"]}
  cls.controls={c["claim"]:c for c in cls.d["source_controls"]}
  cls.formal={c["theorem"]:c for c in cls.d["formal_mapping"]}
 def row(self,r):return self.rows["Exod."+r]
 def test_regeneration(self):
  self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d));self.assertEqual(m.REGISTRY.read_text(),m.dump(m.registry()))
 def test_scope(self):self.assertEqual(self.d["metrics"]["draft_verses"],108)
 def test_coverage(self):self.assertEqual(self.d["metrics"]["paired_rows"],82)
 def test_absent_native(self):
  self.assertEqual({r for r,g in m.MAPPING.items() if g is None},{"35.8","35.18"}|{f"36.{i}" for i in range(10,34)})
  for r in m.ABSENT:self.assertEqual(self.row(r)["swete"]["status"],"ABSENT");self.assertIsNone(self.row(r)["swete"]["text"])
 def test_reorder(self):self.assertEqual(m.GREEK_ORDER[46:52],["35.17","35.13","35.14","35.16","35.19","35.15"])
 def test_combined_native(self):self.assertEqual(self.row("36.34")["swete"]["native_reference"],"36.34,36b");self.assertEqual(m.GREEK_ORDER[-1],"36.34,36b")
 def test_split(self):self.assertEqual(self.row("36.36")["swete"]["native_reference"],"36.36a");self.assertIn("36.34,36b",self.row("36.36")["swete_group_references"])
 def test_no_duplicate_primary(self):self.assertEqual(len([x for x in m.MAPPING.values() if x]),len(set(x for x in m.MAPPING.values() if x)))
 def test_grouped_clauses(self):self.assertEqual(self.controls["workers_group"]["swete_native_reference"],"36.7")
 def test_writing_subject(self):self.assertIn("I will write",self.row("34.1")["candidate"]);self.assertIn("Write for yourself",self.row("34.27")["candidate"]);self.assertIn("subject implicit",self.row("34.28")["basis_and_alternatives"])
 def test_mercy_and_clearance(self):
  self.assertIn("bearing iniquity",self.row("34.7")["candidate"]);self.assertIn("by no means clearing",self.row("34.7")["candidate"]);self.assertIn("Exod.34.7",self.formal["bearing_and_non_clearance_named"]["source_references"])
 def test_righteousness_variant(self):self.assertIn("preserving righteousness",self.row("34.7")["basis_and_alternatives"])
 def test_covenant_snare(self):self.assertIn("snare",self.row("34.12")["candidate"]);self.assertIn("Exod.34.16",self.formal["enticement_warning_named"]["source_references"])
 def test_work_guard(self):self.assertIn("plowing and harvest",self.row("34.21")["candidate"]);self.assertIn("Exod.35.2",self.formal["sanctuary_not_seventh"]["source_references"])
 def test_veil_order(self):self.assertIn("finished speaking",self.row("34.33")["candidate"]);self.assertIn("remove the veil",self.row("34.34")["candidate"]);self.assertIn("put the veil back",self.row("34.35")["candidate"])
 def test_radiance_subject(self):self.assertIn("Moses did not know",self.row("34.29")["candidate"]);self.assertIn("skin of Moses' face",self.row("34.35")["candidate"])
 def test_reception(self):
  self.assertEqual([x["reference"] for x in self.d["nt_reception_witnesses"]],[f"2 Cor 3:{i}" for i in range(14,19)])
  self.assertTrue(any(e["target"]=="2 Cor 3:16" for e in self.d["reception_edges"]))
  self.assertIn("3:7–13",self.d["reception_gap"])
 def test_voluntary(self):self.assertIn("willing of heart",self.row("35.5")["candidate"]);self.assertIn("freewill",self.row("35.29")["candidate"])
 def test_ruach_edition(self):self.assertIn("spirit",self.row("35.21")["candidate"]);self.assertIn("ψυχῇ",self.controls["willing_spirit"]["swete_phrase"])
 def test_women_skill(self):self.assertIn("wise-hearted woman",self.row("35.25")["candidate"])
 def test_teachers(self):
  self.assertEqual(self.formal["oholiab_named_teacher"]["source_references"],["Exod.35.34"])
  self.assertIn("Oholiab",self.row("35.34")["candidate"])
 def test_worker_report(self):self.assertIn("more than enough",self.row("36.5")["candidate"]);self.assertIn("restrained",self.row("36.6")["candidate"]);self.assertIn("left over",self.row("36.7")["candidate"])
 def test_sufficiency_formal(self):self.assertEqual(len(self.formal["no_request_at_sufficiency"]["source_references"]),3)
 def test_plan_pairs(self):self.assertEqual(len(self.d["plan_execution"]["pairs"]),31)
 def test_plan_unmatched(self):self.assertEqual([x["native_reference"] for x in self.d["plan_execution"]["instruction_only_in_this_comparison"]],m.PLAN_UNMATCHED)
 def test_geometry(self):
  p={x["execution"]["native_reference"]:x for x in self.d["plan_execution"]["pairs"]}
  self.assertEqual(p["36.30"]["plan"]["native_reference"],"26.25");self.assertEqual(p["36.9"]["plan"]["native_reference"],"26.2")
 def test_entrance_cherubim_variant(self):self.assertIn("Swete adds cherubim",self.row("36.37")["basis_and_alternatives"])
 def test_controls(self):self.assertEqual(len(self.controls),95)
 def test_formal(self):self.assertEqual(len(self.formal),53)
 def test_gate(self):self.assertEqual(self.d["release"],"BLOCKED");self.assertEqual(self.d["human_approved"],0);self.assertTrue(all(r["release"]=="BLOCKED" for r in self.rows.values()))
if __name__=="__main__":unittest.main()
