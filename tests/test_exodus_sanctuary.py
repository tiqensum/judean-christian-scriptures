import json,re,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_sanctuary as e
class ExodusSanctuary(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=e.generate();cls.r={x["reference"]:x for x in cls.d["decisions"]};cls.nt={x["reference"]:x for x in cls.d["nt_reception_witnesses"]}
 def test_regeneration(self):
  self.assertEqual(json.loads(e.OUT.read_text()),self.d)
  self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
  self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
 def test_metrics(self):
  self.assertEqual(self.d["metrics"],{"draft_verses":98,"reviewed":98,"bounded_open":41,"hebrew_rows":98,"greek_rows":98,"paired_rows":97,"absent_primary":1,"shifted_labels":1,"group_alignments":3,"supplemental_rows":1,"source_controls":93,"nt_reception_verses":19,"nt_reception_tokens":373,"formal_theorems":50})
 def test_projection_hashes(self):
  for n,h in e.PINNED.items():self.assertEqual(e.sha((e.SOURCE/n).read_bytes()),h)
 def test_omitted_material(self):
  self.assertEqual(self.r["Exod.25.6"]["swete"]["status"],"ABSENT")
  self.assertIsNone(self.r["Exod.25.6"]["swete"]["native_reference"])
  self.assertIn("Oil for lighting",self.r["Exod.25.6"]["candidate"])
  self.assertEqual(self.r["Exod.25.7"]["swete"]["native_reference"],"25.7")
 def test_native_split_order(self):
  order=self.d["alignment"]["swete_native_order"]
  self.assertEqual(order[32:35],["25.34a","25.35","25.34b"])
  self.assertEqual(self.r["Exod.25.34"]["swete"]["native_reference"],"25.34a")
  self.assertEqual(self.d["alignment"]["supplemental_swete"][0]["native_reference"],"25.34b")
 def test_every_greek_row_retained(self):
  g={r["swete"]["native_reference"] for r in self.r.values() if r["swete"]["status"]=="PRESENT"}
  sup={r["native_reference"] for r in self.d["alignment"]["supplemental_swete"]}
  self.assertFalse(g&sup)
  self.assertEqual(g|sup,set(e.GREEK_ORDER))
 def test_group_redistribution(self):
  self.assertEqual(self.r["Exod.25.25"]["swete_group_references"],["25.24","25.25"])
  self.assertEqual(self.r["Exod.25.27"]["swete_group_references"],["25.26","25.27"])
  self.assertEqual(self.r["Exod.25.35"]["swete_group_references"],["25.34a","25.35","25.34b"])
 def test_contribution_willingness(self):
  self.assertIn("whose heart moves him willingly",self.r["Exod.25.2"]["candidate"])
 def test_dwell_appearance(self):
  self.assertIn("dwell in their midst",self.r["Exod.25.8"]["candidate"])
  self.assertIn("ὀφθήσομαι ἐν ὑμῖν",self.r["Exod.25.8"]["swete"]["text"])
  self.assertIn("pattern of the dwelling",self.r["Exod.25.9"]["candidate"])
 def test_kapporet(self):
  self.assertIn("kapporet of pure gold",self.r["Exod.25.17"]["candidate"])
  self.assertIn("ἱλαστήριον ἐπίθεμα",self.r["Exod.25.17"]["swete"]["text"])
  self.assertIn("above the kapporet",self.r["Exod.25.22"]["candidate"])
  self.assertIn("between the two cherubim",self.r["Exod.25.22"]["candidate"])
 def test_ark_placement(self):
  self.assertIn("testimony",self.r["Exod.25.16"]["candidate"])
  self.assertIn("upon the ark from above",self.r["Exod.25.21"]["candidate"])
  self.assertIn("shall not be removed",self.r["Exod.25.15"]["candidate"])
 def test_furnishings(self):
  self.assertIn("table of acacia wood",self.r["Exod.25.23"]["candidate"])
  self.assertIn("τράπεζαν χρυσῆν",self.r["Exod.25.23"]["swete"]["text"])
  self.assertIn("bread of the presence",self.r["Exod.25.30"]["candidate"])
  self.assertIn("Six branches",self.r["Exod.25.32"]["candidate"])
  self.assertIn("seven lamps",self.r["Exod.25.37"]["candidate"])
 def test_curtains(self):
  self.assertIn("ten curtains",self.r["Exod.26.1"]["candidate"])
  self.assertIn("eleven curtains",self.r["Exod.26.7"]["candidate"])
  self.assertIn("fifty clasps of gold",self.r["Exod.26.6"]["candidate"])
  self.assertIn("fifty bronze clasps",self.r["Exod.26.11"]["candidate"])
 def test_supports(self):
  self.assertIn("Forty silver sockets",self.r["Exod.26.19"]["candidate"])
  self.assertIn("eight boards",self.r["Exod.26.25"]["candidate"])
  self.assertIn("sixteen sockets",self.r["Exod.26.25"]["candidate"])
 def test_frame_orientation_variant(self):
  self.assertIn("southward",self.r["Exod.26.18"]["candidate"])
  self.assertIn("πρὸς βορρᾶν",self.r["Exod.26.18"]["swete"]["text"])
  self.assertIn("north",self.r["Exod.26.20"]["candidate"])
  self.assertIn("πρὸς νότον",self.r["Exod.26.20"]["swete"]["text"])
 def test_sacred_zones(self):
  self.assertIn("separate for you the holy place from the holy of holies",self.r["Exod.26.33"]["candidate"])
  self.assertIn("kapporet upon the ark",self.r["Exod.26.34"]["candidate"])
  self.assertIn("κατακαλύψεις τῷ καταπετάσματι",self.r["Exod.26.34"]["swete"]["text"])
  self.assertIn("table outside the veil",self.r["Exod.26.35"]["candidate"])
 def test_entry_screen(self):
  self.assertIn("screen for the entrance",self.r["Exod.26.36"]["candidate"])
  self.assertIn("five bronze sockets",self.r["Exod.26.37"]["candidate"])
  self.assertIn("four silver sockets",self.r["Exod.26.32"]["candidate"])
 def test_court_geometry(self):
  self.assertIn("square shall the altar be",self.r["Exod.27.1"]["candidate"])
  self.assertIn("fifteen cubits",self.r["Exod.27.15"]["candidate"])
  self.assertIn("twenty cubits",self.r["Exod.27.16"]["candidate"])
  self.assertIn("τὸ ὕψος",self.r["Exod.27.16"]["swete"]["text"])
  self.assertIn("eastward",self.r["Exod.27.13"]["candidate"])
  self.assertIn("πρὸς νότον",self.r["Exod.27.13"]["swete"]["text"])
 def test_lamp_service(self):
  self.assertIn("continually",self.r["Exod.27.20"]["candidate"])
  self.assertIn("Aaron and his sons",self.r["Exod.27.21"]["candidate"])
  self.assertIn("from evening until morning",self.r["Exod.27.21"]["candidate"])
 def test_reception(self):
  self.assertIn("ἱλαστήριον",self.nt["Rom 3:25"]["joined_text"])
  self.assertIn("ἱλαστήριον",self.nt["Heb 9:5"]["joined_text"])
  self.assertIn("καταπετάσματος",self.nt["Heb 10:20"]["joined_text"])
  self.assertIn("σκηνώσει",self.nt["Rev 21:3"]["joined_text"])
  self.assertEqual(len(self.d["reception_edges"]),17)
 def test_formal_surface(self):
  s=(e.ROOT/"formal/SanctuaryDwellingPattern.lean").read_text()
  self.assertEqual(re.findall(r"^theorem (\w+)",s,re.M),[x["theorem"] for x in self.d["formal_mapping"]])
  self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
 def test_release(self):
  self.assertEqual(self.d["release"],"BLOCKED")
  self.assertEqual(self.d["human_approved"],0)
  self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
