import json,re,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_opening as e

class ExodusOpening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate()
        cls.r={x["reference"]:x for x in cls.d["decisions"]}
    def test_reproducible(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        self.assertEqual(self.d["metrics"],{"draft_verses":69,"reviewed":69,"bounded_open":22,"hebrew_rows":69,"greek_rows":69,"nt_reception_rows":36})
        self.assertEqual(len(self.r),69)
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(r["release"]=="BLOCKED" for r in self.r.values()))
    def test_variant_count(self):
        r=self.r["Exod.1.5"]
        self.assertIn("seventy persons",r["candidate"])
        self.assertIn("πέντε καὶ ἑβδομήκοντα",r["swete"]["text"])
        self.assertIn("seventy-five",r["basis_and_alternatives"])
        self.assertEqual(r["status"],"O")
    def test_variant_households(self):
        r=self.r["Exod.1.21"]
        self.assertIn("he made households",r["candidate"])
        self.assertIn("ἐποίησαν ἑαυταῖς",r["swete"]["text"])
        self.assertEqual(r["status"],"O")
    def test_remembrance_and_knowledge(self):
        self.assertIn("remembered his covenant",self.r["Exod.2.24"]["candidate"])
        r=self.r["Exod.2.25"]
        self.assertTrue(r["candidate"].endswith("God knew."))
        self.assertIn("ἐγνώσθη αὐτοῖς",r["swete"]["text"])
        self.assertEqual(r["status"],"O")
    def test_name_and_reception(self):
        self.assertIn("I will be with you",self.r["Exod.3.12"]["candidate"])
        r=self.r["Exod.3.14"]
        self.assertIn("I will be what I will be",r["candidate"])
        self.assertIn("I am who I am",r["basis_and_alternatives"])
        self.assertIn("Ἐγώ εἰμι ὁ ὤν",r["swete"]["text"])
        self.assertEqual(r["status"],"O")
        nt={n["reference"]:n["text"] for n in self.d["nt_reception_witnesses"]}
        self.assertIn("ἐγὼ εἰμί",nt["John.8.58"])
        self.assertNotIn("ὁ ὤν",nt["John.8.58"])
    def test_distinguish_agency(self):
        self.assertIn("messenger of YHWH",self.r["Exod.3.2"]["candidate"])
        self.assertIn("God called",self.r["Exod.3.4"]["candidate"])
        self.assertIn("Who appointed you",self.r["Exod.2.14"]["candidate"])
        self.assertIn("I will send you",self.r["Exod.3.10"]["candidate"])
    def test_formal_surface(self):
        f=e.ROOT/"formal/OpeningCovenantAgency.lean"
        s=f.read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),24)
        self.assertNotRegex(re.sub(r"--[^\n]*","",s),r"\b(sorry|admit|axiom)\b")
        self.assertFalse((e.ROOT/"formal/Opening_Covenant_Agency.thy").exists())
