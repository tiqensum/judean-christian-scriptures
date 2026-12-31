import unittest, sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_intercession as m
class ExodusIntercession(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.rows={row["reference"]:row for row in cls.d["decisions"]};cls.controls={c["claim"]:c for c in cls.d["source_controls"]};cls.formal={c["theorem"]:c for c in cls.d["formal_mapping"]}
 def row(self,r):return self.rows["Exod."+r]
 def test_regeneration(self):
  self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d));self.assertEqual(m.REGISTRY.read_text(),m.dump(m.registry()))
 def test_scope(self):self.assertEqual(self.d["metrics"]["draft_verses"],76)
 def test_coverage(self):self.assertEqual(self.d["metrics"]["paired_rows"],75)
 def test_omission(self):
  r=self.row("32.9");self.assertEqual(r["swete"]["status"],"ABSENT");self.assertIsNone(r["swete"]["text"]);self.assertEqual(r["swete_group_references"],[]);self.assertEqual(r["status"],"O")
 def test_native_order(self):self.assertEqual(self.d["alignment"]["swete_native_order"],[r for r in m.EXPECTED if r!="32.9"])
 def test_altar_group(self):self.assertEqual(self.row("31.9")["swete_group_references"],["31.8","31.9"])
 def test_spirit_scope(self):
  self.assertIn("spirit of God",self.row("31.3")["candidate"]);self.assertIn("workmanship",self.row("31.3")["candidate"]);self.assertIn("wise-hearted",self.row("31.6")["candidate"])
 def test_sabbath_parties(self):self.assertEqual(self.formal["sign_between_named_parties"]["source_references"],["Exod.31.13","Exod.31.16","Exod.31.17"])
 def test_naphash(self):self.assertIn("refreshed",self.row("31.17")["candidate"])
 def test_speaker_variant(self):self.assertIn("They said",self.row("32.4")["candidate"]);self.assertIn("singular speaker",self.row("32.4")["basis_and_alternatives"])
 def test_aaron_report(self):self.assertEqual(self.formal["aaron_report_not_narration"]["source_references"],["Exod.32.4","Exod.32.24"])
 def test_appeals(self):
  for k,r in [("deliverance_appeal","32.11"),("reputational_appeal","32.12"),("oath_appeal","32.13")]:self.assertEqual(self.formal[k]["source_references"],["Exod."+r])
 def test_relenting_accountability(self):
  self.assertIn("relented",self.row("32.14")["candidate"]);self.assertIn("visit their sin",self.row("32.34")["candidate"]);self.assertIn("Exod.32.35",self.formal["sparing_does_not_entail_no_accountability"]["source_references"])
 def test_uncertain_atonement(self):self.assertIn("perhaps",self.row("32.30")["candidate"]);self.assertEqual(self.row("32.30")["status"],"O")
 def test_erasure_conditions(self):
  self.assertIn("if not",self.row("32.32")["candidate"]);self.assertIn("Whoever has sinned against me",self.row("32.33")["candidate"])
 def test_presence(self):
  for r,k in [("33.2","messenger"),("33.3","not go up in your midst"),("33.14","My presence")]:self.assertIn(k,self.row(r)["candidate"])
 def test_tent(self):self.assertIn("outside the camp",self.row("33.7")["candidate"]);self.assertIn("do not identify",self.row("33.7")["basis_and_alternatives"])
 def test_face_distinctions(self):
  self.assertIn("speak to Moses face to face",self.row("33.11")["candidate"]);self.assertIn("cannot see my face",self.row("33.20")["candidate"]);self.assertIn("see my back",self.row("33.23")["candidate"])
 def test_edition_requests(self):
  self.assertIn("your way",self.row("33.13")["candidate"]);self.assertIn("your glory",self.row("33.18")["candidate"]);self.assertEqual(self.controls["way_self_variant"]["swete_phrase"].casefold(), self.controls["glory_self_variant"]["swete_phrase"].casefold())
 def test_romans_quote(self):self.assertTrue(any(e["target"]=="Rom 9:15" and e["relation"]=="explicit quotation" for e in self.d["reception_edges"]))
 def test_hebrews_reception(self):self.assertTrue(any(e["target"]=="Heb 4:4" and "no claim direct citation" in e["scope"] for e in self.d["reception_edges"]))
 def test_witnesses(self):self.assertEqual((self.d["metrics"]["nt_reception_verses"],self.d["metrics"]["nt_reception_tokens"]),(19,307))
 def test_controls(self):self.assertEqual(len(self.controls),74)
 def test_theorem_surface(self):self.assertEqual(len(self.formal),48)
 def test_gate(self):self.assertEqual(self.d["release"],"BLOCKED");self.assertEqual(self.d["human_approved"],0);self.assertTrue(all(r["release"]=="BLOCKED" for r in self.rows.values()))
if __name__=="__main__":unittest.main()
