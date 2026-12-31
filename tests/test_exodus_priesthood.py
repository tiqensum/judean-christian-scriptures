import json,re,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_priesthood as e
class ExodusPriesthood(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=e.generate();cls.r={x["reference"]:x for x in cls.d["decisions"]};cls.nt={x["reference"]:x for x in cls.d["nt_reception_witnesses"]}
 def test_regeneration(self):
  self.assertEqual(json.loads(e.OUT.read_text()),self.d)
  self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
  self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
 def test_metrics(self):
  self.assertEqual(self.d["metrics"],{"draft_verses":127,"reviewed":127,"bounded_open":50,"hebrew_rows":127,"greek_rows":123,"paired_rows":123,"absent_primary":4,"reordered_groups":1,"group_alignments":4,"supplemental_rows":0,"source_controls":96,"nt_reception_verses":21,"nt_reception_tokens":391,"formal_theorems":58})
 def test_pinned(self):
  for n,h in e.PINNED.items():self.assertEqual(e.sha((e.SOURCE/n).read_bytes()),h)
 def test_omissions(self):
  self.assertEqual({r[5:] for r,v in self.r.items() if v["swete"]["status"]=="ABSENT"},e.ABSENT)
  for x in e.ABSENT:self.assertIsNone(self.r["Exod."+x]["swete"]["native_reference"])
 def test_reordered(self):
  self.assertEqual(self.d["alignment"]["swete_native_order"][22:25],["28.29","28.24","28.25"])
  self.assertEqual(self.r["Exod.28.28"]["swete_group_references"],["28.22","28.29","28.24","28.25"])
 def test_all_rows_retained(self):
  g={r["swete"]["native_reference"] for r in self.r.values() if r["swete"]["status"]=="PRESENT"}
  self.assertEqual(g,set(e.GREEK_ORDER))
 def test_priestly_appointment(self):
  self.assertIn("Nadab and Abihu, Eleazar and Ithamar",self.r["Exod.28.1"]["candidate"])
  self.assertIn("spirit of wisdom",self.r["Exod.28.3"]["candidate"])
  self.assertIn("πνεύματος αἰσθήσεως",self.r["Exod.28.3"]["swete"]["text"])
 def test_representation(self):
  self.assertIn("six names",self.r["Exod.28.10"]["candidate"])
  self.assertIn("two shoulders for remembrance",self.r["Exod.28.12"]["candidate"])
  self.assertIn("twelve tribes",self.r["Exod.28.21"]["candidate"])
  self.assertIn("upon his heart",self.r["Exod.28.29"]["candidate"])
 def test_judgment_urim(self):
  self.assertIn("Urim and the Thummim",self.r["Exod.28.30"]["candidate"])
  self.assertIn("τὴν δήλωσιν καὶ τὴν ἀλήθειαν",self.r["Exod.28.30"]["swete"]["text"])
  self.assertIn("judgment of the sons of Israel upon his heart",self.r["Exod.28.30"]["candidate"])
 def test_bearing_gift_inequity(self):
  self.assertIn("HOLINESS TO YHWH",self.r["Exod.28.36"]["candidate"])
  self.assertIn("iniquity of the holy things",self.r["Exod.28.38"]["candidate"])
  self.assertIn("for acceptance for them",self.r["Exod.28.38"]["candidate"])
 def test_installation_order(self):
  self.assertIn("wash them with water",self.r["Exod.29.4"]["candidate"])
  self.assertIn("clothe Aaron",self.r["Exod.29.5"]["candidate"])
  self.assertIn("anoint him",self.r["Exod.29.7"]["candidate"])
  self.assertIn("fill the hand",self.r["Exod.29.9"]["candidate"])
 def test_rites_distinct(self):
  self.assertIn("purification offering",self.r["Exod.29.14"]["candidate"])
  self.assertIn("whole ram",self.r["Exod.29.18"]["candidate"])
  self.assertIn("ram of installation",self.r["Exod.29.22"]["candidate"])
 def test_blood_location(self):
  self.assertIn("horns of the altar",self.r["Exod.29.12"]["candidate"])
  self.assertIn("great toes",self.r["Exod.29.20"]["candidate"])
  self.assertIn("some anointing oil",self.r["Exod.29.21"]["candidate"])
  self.assertIn("αἷμα τοῦ κριοῦ προσχεεῖς",self.r["Exod.29.21"]["swete"]["text"])
  self.assertEqual(self.r["Exod.29.20"]["swete_group_references"],["29.20","29.21"])
 def test_meal_restrictions(self):
  self.assertIn("unauthorized person shall not eat",self.r["Exod.29.33"]["candidate"])
  self.assertIn("shall not be eaten",self.r["Exod.29.34"]["candidate"])
 def test_seven_day_scopes(self):
  self.assertIn("seven days you shall fill their hands",self.r["Exod.29.35"]["candidate"])
  self.assertIn("Seven days make atonement upon the altar",self.r["Exod.29.37"]["candidate"])
 def test_dwell_purpose(self):
  self.assertIn("dwell in the midst",self.r["Exod.29.45"]["candidate"])
  self.assertIn("ἐπικληθήσομαι",self.r["Exod.29.45"]["swete"]["text"])
  self.assertIn("to dwell in their midst",self.r["Exod.29.46"]["candidate"])
 def test_daily_annual(self):
  self.assertIn("in the morning",self.r["Exod.29.39"]["candidate"])
  self.assertIn("morning by morning",self.r["Exod.30.7"]["candidate"])
  self.assertIn("between the evenings",self.r["Exod.30.8"]["candidate"])
  self.assertIn("once in the year",self.r["Exod.30.10"]["candidate"])
 def test_incense_restrictions(self):
  self.assertIn("unauthorized incense",self.r["Exod.30.9"]["candidate"])
  self.assertIn("nor pour a libation",self.r["Exod.30.9"]["candidate"])
 def test_census_ransom(self):
  self.assertIn("ransom for his life",self.r["Exod.30.12"]["candidate"])
  self.assertIn("λύτρα τῆς ψυχῆς",self.r["Exod.30.12"]["swete"]["text"])
  self.assertIn("twenty gerahs",self.r["Exod.30.13"]["candidate"])
  self.assertIn("twenty years old and upward",self.r["Exod.30.14"]["candidate"])
  self.assertIn("rich shall not increase",self.r["Exod.30.15"]["candidate"])
  self.assertIn("money of the atonements",self.r["Exod.30.16"]["candidate"])
 def test_washing(self):
  self.assertIn("between the tent of meeting and the altar",self.r["Exod.30.18"]["candidate"])
  self.assertIn("their hands and their feet",self.r["Exod.30.19"]["candidate"])
  self.assertIn("that they not die",self.r["Exod.30.20"]["candidate"])
 def test_sacred_products(self):
  self.assertIn("make another like it",self.r["Exod.30.32"]["candidate"])
  self.assertIn("shall not make for yourselves",self.r["Exod.30.37"]["candidate"])
  self.assertIn("like to smell it",self.r["Exod.30.38"]["candidate"])
 def test_reception(self):
  self.assertEqual(len(self.d["reception_edges"]),17)
  self.assertIn("τετελειωμένον",self.nt["Heb 7:28"]["joined_text"])
  self.assertIn("σχεδὸν ἐν αἵματι",self.nt["Heb 9:22"]["joined_text"])
  self.assertIn("καθαριεῖ τὴν συνείδησιν",self.nt["Heb 9:14"]["joined_text"])
  self.assertIn("αἱ προσευχαὶ τῶν ἁγίων",self.nt["Rev 5:8"]["joined_text"])
 def test_formal(self):
  s=(e.ROOT/"formal/PriesthoodConsecrationAtonement.lean").read_text()
  self.assertEqual(re.findall(r"^theorem (\w+)",s,re.M),[x["theorem"] for x in self.d["formal_mapping"]])
  self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
 def test_release(self):
  self.assertEqual(self.d["release"],"BLOCKED")
  self.assertEqual(self.d["human_approved"],0)
  self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
