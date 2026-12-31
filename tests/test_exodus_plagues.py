import json,sys,re,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_plagues as e
class ExodusPlagues(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate()
        cls.r={x["reference"]:x for x in cls.d["decisions"]}
        cls.t=cls.d["hardening_trace"]
    def test_reproducible(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_counts(self):
        for k,v in {"draft_verses":92,"reviewed":92,"hebrew_rows":92,"greek_rows":92,"shifted_labels":32,"hardening_trace_events":12}.items():
            self.assertEqual(self.d["metrics"][k],v)
    def test_bijective_native_alignment(self):
        self.assertEqual(self.r["Exod.7.26"]["swete"]["native_reference"],"8.1")
        self.assertEqual(self.r["Exod.7.29"]["swete"]["native_reference"],"8.4")
        self.assertEqual(self.r["Exod.8.11"]["swete"]["native_reference"],"8.15")
        self.assertEqual(self.r["Exod.8.28"]["swete"]["native_reference"],"8.32")
        self.assertEqual(len({x["swete"]["native_reference"] for x in self.r.values()}),92)
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
    def test_prediction_vs_narration(self):
        self.assertEqual([x["reference"] for x in self.t if x["mode"]=="prediction"],["Exod.4.21","Exod.7.3"])
        self.assertEqual([x["reference"] for x in self.t if x["mode"]=="narration" and x["grammatical_subject"]=="yhwh"],["Exod.9.12"])
    def test_self_hardening(self):
        self.assertEqual([x["reference"] for x in self.t if x["grammatical_subject"]=="pharaoh"],["Exod.8.11","Exod.8.28","Exod.9.34"])
        self.assertIn("he made his heart heavy",self.r["Exod.8.11"]["candidate"])
        self.assertIn("ἐβαρύνθη ἡ καρδία",self.r["Exod.8.11"]["swete"]["text"])
        self.assertEqual(self.r["Exod.8.11"]["status"],"O")
    def test_roots_and_subjects(self):
        self.assertEqual({x["hebrew_root"] for x in self.t},{"chazaq","kabed","qashah"})
        self.assertEqual([x["reference"] for x in self.t if x["grammatical_subject"]=="heart" and x["mode"]=="narration"],["Exod.7.13","Exod.7.22","Exod.8.15","Exod.9.7","Exod.9.35"])
    def test_staff_and_imitation(self):
        self.assertIn("great serpent",self.r["Exod.7.9"]["candidate"])
        self.assertIn("snake",self.r["Exod.7.15"]["candidate"])
        self.assertIn("swallowed their staffs",self.r["Exod.7.12"]["candidate"])
        self.assertIn("they could not",self.r["Exod.8.14"]["candidate"])
        self.assertIn("could not stand",self.r["Exod.9.11"]["candidate"])
    def test_scope_and_warning(self):
        self.assertIn("in the field",self.r["Exod.9.3"]["candidate"])
        self.assertIn("all the livestock of Egypt died",self.r["Exod.9.6"]["candidate"])
        self.assertEqual(self.r["Exod.9.6"]["status"],"O")
        self.assertIn("livestock",self.r["Exod.9.19"]["candidate"])
        self.assertIn("feared the word",self.r["Exod.9.20"]["candidate"])
        self.assertIn("did not set his heart",self.r["Exod.9.21"]["candidate"])
    def test_distinction_confession(self):
        self.assertIn("Goshen",self.r["Exod.8.18"]["candidate"])
        self.assertIn("Goshen",self.r["Exod.9.26"]["candidate"])
        self.assertIn("I have sinned",self.r["Exod.9.27"]["candidate"])
        self.assertIn("sinned yet again",self.r["Exod.9.34"]["candidate"])
        self.assertIn("do not yet fear",self.r["Exod.9.30"]["candidate"])
    def test_preservation_quotation(self):
        self.assertIn("caused you to stand",self.r["Exod.9.16"]["candidate"])
        self.assertIn("διετηρήθης",self.r["Exod.9.16"]["swete"]["text"])
        nt={x["reference"]:x for x in self.d["nt_reception_witnesses"]}
        self.assertIn("ἐξήγειρά",nt["Rom.9.17"]["text"])
        self.assertEqual(nt["Rom.9.17"]["source_checkpoint"],"057")
        self.assertEqual([x["source"] for x in self.d["reception_edges"] if x["relation"].startswith("explicit quotation")],["Exod.9.16"])
    def test_formal_surface(self):
        s=(e.ROOT/"formal/PlagueHardeningAgency.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),23)
        self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
