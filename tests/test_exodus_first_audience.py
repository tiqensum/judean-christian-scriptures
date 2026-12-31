import json,re,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_first_audience as e

class ExodusFirstAudience(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate()
        cls.r={x["reference"]:x for x in cls.d["decisions"]}
    def test_reproducible(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        self.assertEqual(self.d["metrics"],{"draft_verses":84,"reviewed":84,"bounded_open":33,"hebrew_rows":84,"greek_rows":83,"greek_native_labels_absent":1,"nt_reception_rows":19})
        self.assertEqual(len(self.r),84)
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(r["release"]=="BLOCKED" for r in self.r.values()))
    def test_hardening_and_refusal(self):
        r=self.r["Exod.4.21"]
        self.assertIn("I will strengthen his heart",r["candidate"])
        self.assertIn("σκληρυνῶ",r["swete"]["text"])
        self.assertEqual(r["status"],"O")
        self.assertIn("I will not send Israel away",self.r["Exod.5.2"]["candidate"])
    def test_firstborn_referents_and_role(self):
        self.assertIn("Israel is my son, my firstborn",self.r["Exod.4.22"]["candidate"])
        self.assertIn("your son, your firstborn",self.r["Exod.4.23"]["candidate"])
        self.assertIn("Reuben, Israel's firstborn",self.r["Exod.6.14"]["candidate"])
        self.assertIn("as God to him",self.r["Exod.4.16"]["candidate"])
    def test_lodging_ambiguity(self):
        self.assertIn("YHWH met him",self.r["Exod.4.24"]["candidate"])
        self.assertIn("ἄγγελος Κυρίου",self.r["Exod.4.24"]["swete"]["text"])
        self.assertIn("bridegroom of blood",self.r["Exod.4.25"]["candidate"])
        self.assertEqual(self.r["Exod.4.26"]["swete"]["status"],"NATIVE_LABEL_ABSENT")
        self.assertIsNone(self.r["Exod.4.26"]["swete"]["text"])
        self.assertTrue(all(self.r["Exod.4."+str(i)]["status"]=="O" for i in (24,25,26)))
    def test_oppression_and_hearing(self):
        self.assertIn("will not",self.r["Exod.5.18"]["candidate"])
        self.assertIn("quota",self.r["Exod.5.8"]["candidate"])
        self.assertIn("believed",self.r["Exod.4.31"]["candidate"])
        self.assertIn("shortness of spirit and hard labor",self.r["Exod.6.9"]["candidate"])
    def test_name_and_promises(self):
        self.assertIn("El Shaddai",self.r["Exod.6.3"]["candidate"])
        self.assertIn("did not make myself known",self.r["Exod.6.3"]["candidate"])
        self.assertEqual(self.r["Exod.6.3"]["status"],"O")
        self.assertIn("my covenant",self.r["Exod.6.5"]["candidate"])
        self.assertIn("διαθήκης ὑμῶν",self.r["Exod.6.5"]["swete"]["text"])
        self.assertIn("redeem you",self.r["Exod.6.6"]["candidate"])
        self.assertIn("as a people",self.r["Exod.6.7"]["candidate"])
        self.assertIn("as a possession",self.r["Exod.6.8"]["candidate"])
    def test_genealogy_variants(self):
        self.assertIn("one hundred thirty-three",self.r["Exod.6.18"]["candidate"])
        self.assertIn("ἑκατὸν τριάκοντα ἔτη",self.r["Exod.6.18"]["swete"]["text"])
        r=self.r["Exod.6.20"]
        self.assertIn("his aunt",r["candidate"])
        self.assertIn("Μαριὰμ",r["swete"]["text"])
        self.assertIn("one hundred thirty-seven",r["candidate"])
        self.assertIn("ἑκατὸν τριάκοντα δύο",r["swete"]["text"])
        self.assertEqual(r["status"],"O")
    def test_reception_scope(self):
        nt={r["reference"]:r for r in self.d["nt_reception_witnesses"]}
        self.assertEqual(nt["Acts.13.17"]["scope"],"current lexical correspondence")
        self.assertTrue(nt["Rom.9.17"]["scope"].startswith("forward context"))
        self.assertFalse(any(x["relation"]=="direct quotation" for x in self.d["reception_edges"]))
    def test_formal_surface(self):
        s=(e.ROOT/"formal/FirstbornCovenantAgency.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),23)
        self.assertNotRegex(re.sub(r"--[^\n]*","",s),r"\b(sorry|admit|axiom)\b")
        self.assertFalse((e.ROOT/"formal/Firstborn_Covenant_Agency.thy").exists())
