import json,sys,re,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_manna_governance as e
class ExodusMannaGovernance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate(); cls.r={x["reference"]:x for x in cls.d["decisions"]}
        cls.nt={x["native_reference"]:x for x in cls.d["nt_reception_witnesses"]}
    def test_reproducible(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        for k,v in {"draft_verses":79,"reviewed":79,"hebrew_rows":79,"greek_rows":79,"bounded_open":16,"source_controls":51,"nt_reception_rows":11,"formal_theorems":33}.items():
            self.assertEqual(self.d["metrics"][k],v)
        self.assertTrue(all(x["hebrew"]["native_reference"]==x["swete"]["native_reference"] for x in self.r.values()))
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
    def test_test_direction(self):
        self.assertIn("I may test them",self.r["Exod.16.4"]["candidate"])
        self.assertIn("you test YHWH",self.r["Exod.17.2"]["candidate"])
        self.assertIn("Is YHWH in our midst or not?",self.r["Exod.17.7"]["candidate"])
    def test_collection_and_measurement(self):
        self.assertIn("number of your persons", self.r["Exod.16.16"]["candidate"])
        self.assertIn("some much and some little",self.r["Exod.16.17"]["candidate"])
        self.assertIn("no surplus",self.r["Exod.16.18"]["candidate"])
        self.assertIn("no shortage",self.r["Exod.16.18"]["candidate"])
        self.assertIn("mechanism not specified", self.r["Exod.16.18"]["basis_and_alternatives"])
    def test_keeping(self):
        self.assertIn("bred worms and stank",self.r["Exod.16.20"]["candidate"])
        self.assertIn("set aside all the surplus",self.r["Exod.16.23"]["candidate"])
        self.assertIn("did not stink",self.r["Exod.16.24"]["candidate"])
        self.assertIn("for your generations",self.r["Exod.16.32"]["candidate"])
    def test_sabbath_provision(self):
        self.assertIn("two omers",self.r["Exod.16.22"]["candidate"])
        self.assertIn("there will be none",self.r["Exod.16.26"]["candidate"])
        self.assertIn("some of the people",self.r["Exod.16.27"]["candidate"])
        self.assertIn("YHWH has given you the Sabbath",self.r["Exod.16.29"]["candidate"])
        self.assertIn("bread for two days",self.r["Exod.16.29"]["candidate"])
    def test_jar_and_testimony(self):
        self.assertIn("one jar",self.r["Exod.16.33"]["candidate"])
        self.assertIn("στάμνον χρυσοῦν",self.r["Exod.16.33"]["swete"]["text"])
        self.assertIn("before the testimony",self.r["Exod.16.34"]["candidate"])
        self.assertIn("στάμνος χρυσῆ",self.nt["Heb.9.4"]["text"])
    def test_supported_hands(self):
        self.assertIn("raised his hand",self.r["Exod.17.11"]["candidate"])
        self.assertIn("Aaron and Hur supported",self.r["Exod.17.12"]["candidate"])
        self.assertIn("remained steady",self.r["Exod.17.12"]["candidate"])
        self.assertIn("ἐστηριγμέναι",self.r["Exod.17.12"]["swete"]["text"])
    def test_variant_boundaries(self):
        self.assertIn("YHWH is my banner",self.r["Exod.17.15"]["candidate"])
        self.assertIn("καταφυγή μου",self.r["Exod.17.15"]["swete"]["text"])
        self.assertEqual(self.r["Exod.17.16"]["status"],"O")
        self.assertIn("ἐν χειρὶ κρυφαίᾳ",self.r["Exod.17.16"]["swete"]["text"])
        self.assertEqual(self.r["Exod.18.11"]["status"],"O")
    def test_teaching_qualification(self):
        self.assertIn("make known to them the way",self.r["Exod.18.20"]["candidate"])
        self.assertIn("men of truth",self.r["Exod.18.21"]["candidate"])
        self.assertIn("illicit gain",self.r["Exod.18.21"]["candidate"])
        self.assertIn("μισοῦντας ὑπερηφανίαν",self.r["Exod.18.21"]["swete"]["text"])
    def test_counsel_vs_implementation(self):
        self.assertIn("Every great matter",self.r["Exod.18.22"]["candidate"])
        self.assertIn("and God commands you",self.r["Exod.18.23"]["candidate"])
        self.assertIn("κατισχύσει σε ὁ θεὸς",self.r["Exod.18.23"]["swete"]["text"])
        self.assertIn("The hard matter",self.r["Exod.18.26"]["candidate"])
        self.assertIn("small matter",self.r["Exod.18.26"]["candidate"])
    def test_nt_reception(self):
        self.assertIn("οὐ Μωϋσῆς δέδωκεν",self.nt["John.6.32"]["text"])
        self.assertIn("ἰσότης",self.nt["2Cor.8.14"]["text"])
        self.assertIn("Ὁ τὸ πολὺ οὐκ ἐπλεόνασεν",self.nt["2Cor.8.15"]["text"])
        self.assertEqual(len(self.d["reception_edges"]),5)
    def test_formal(self):
        s=(e.ROOT/"formal/MannaSabbathDelegatedJudgment.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),33)
        self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
        self.assertEqual([x["theorem"] for x in self.d["formal_mapping"]], re.findall(r"^theorem (\w+)",s,re.M))
