import json,sys,re,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_ratification as e
class ExodusRatification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate();cls.r={x["reference"]:x for x in cls.d["decisions"]};cls.nt={x["reference"]:x for x in cls.d["nt_reception_witnesses"]}
    def test_reproduce(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        for k,v in {"draft_verses":81,"reviewed":81,"bounded_open":28,"hebrew_rows":81,"greek_rows":81,"shifted_labels":30,"source_controls":87,"nt_reception_verses":7,"nt_reception_tokens":118,"formal_theorems":41}.items():
            self.assertEqual(self.d["metrics"][k],v)
    def test_alignment(self):
        for v in range(1,31):
            self.assertEqual(self.r[f"Exod.22.{v}"]["swete"]["native_reference"],f"22.{v+1}")
        self.assertEqual(self.d["prior_context"]["restitution"]["swete"]["native_reference"],"22.1")
        self.assertNotIn("Exod.21.37",self.r)
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
    def test_restitution(self):
        self.assertIn("bloodguilt",self.r["Exod.22.1"]["candidate"])
        self.assertIn("ἀνταποθανεῖται",self.r["Exod.22.2"]["swete"]["text"])
        self.assertIn("repay double",self.r["Exod.22.3"]["candidate"])
        self.assertIn("πέντε μόσχους",self.d["prior_context"]["restitution"]["swete"]["text"])
        self.assertIn("best of his field",self.r["Exod.22.4"]["candidate"])
        self.assertIn("πάντα τὸν ἀγρὸν",self.r["Exod.22.4"]["swete"]["text"])
    def test_bailment(self):
        self.assertIn("if the thief is found",self.r["Exod.22.6"]["candidate"])
        self.assertIn("the matter of both",self.r["Exod.22.8"]["candidate"])
        self.assertIn("an oath of YHWH",self.r["Exod.22.10"]["candidate"])
        self.assertIn("has not laid his hand",self.r["Exod.22.10"]["candidate"])
        self.assertIn("as evidence",self.r["Exod.22.12"]["candidate"])
        self.assertIn("owner not being with it",self.r["Exod.22.13"]["candidate"])
        self.assertIn("If its owner is with it",self.r["Exod.22.14"]["candidate"])
    def test_vulnerable(self):
        self.assertIn("you were sojourners",self.r["Exod.22.20"]["candidate"])
        self.assertIn("widow or orphan",self.r["Exod.22.21"]["candidate"])
        self.assertIn("poor person",self.r["Exod.22.24"]["candidate"])
        self.assertIn("by sunset",self.r["Exod.22.25"]["candidate"])
        self.assertIn("only covering",self.r["Exod.22.26"]["candidate"])
    def test_firstborn_and_holiness(self):
        self.assertIn("firstborn of your sons",self.r["Exod.22.28"]["candidate"])
        self.assertIn("13:13,15",self.r["Exod.22.28"]["basis_and_alternatives"])
        self.assertIn("eighth day",self.r["Exod.22.29"]["candidate"])
        self.assertIn("people of holiness",self.r["Exod.22.30"]["candidate"])
    def test_impartiality(self):
        self.assertIn("false report",self.r["Exod.23.1"]["candidate"])
        self.assertIn("follow the many",self.r["Exod.23.2"]["candidate"])
        self.assertIn("not favor a poor person",self.r["Exod.23.3"]["candidate"])
        self.assertIn("not pervert the judgment",self.r["Exod.23.6"]["candidate"])
        self.assertIn("bribe blinds",self.r["Exod.23.8"]["candidate"])
        self.assertIn("I will not declare",self.r["Exod.23.7"]["candidate"])
        self.assertIn("οὐ δικαιώσεις",self.r["Exod.23.7"]["swete"]["text"])
    def test_enemy_and_sojourner(self):
        self.assertIn("your enemy's ox",self.r["Exod.23.4"]["candidate"])
        self.assertIn("help with him",self.r["Exod.23.5"]["candidate"])
        self.assertIn("experience of the sojourner",self.r["Exod.23.9"]["candidate"])
        self.assertIn("τὴν ψυχὴν τοῦ προσηλύτου",self.r["Exod.23.9"]["swete"]["text"])
    def test_rest_scope(self):
        self.assertIn("needy of your people may eat",self.r["Exod.23.11"]["candidate"])
        self.assertIn("wild animal",self.r["Exod.23.11"]["candidate"])
        self.assertIn("may be refreshed",self.r["Exod.23.12"]["candidate"])
    def test_messenger(self):
        self.assertIn("I am sending a messenger",self.r["Exod.23.20"]["candidate"])
        self.assertIn("my name is within him",self.r["Exod.23.21"]["candidate"])
        self.assertIn("τὸ γὰρ ὄνομά μού ἐστιν ἐπ᾽ αὐτῷ",self.r["Exod.23.21"]["swete"]["text"])
        self.assertIn("his voice and do all that I speak",self.r["Exod.23.22"]["candidate"])
        self.assertIn("τῆς ἐμῆς φωνῆς",self.r["Exod.23.22"]["swete"]["text"])
    def test_greek_expansion(self):
        g=self.r["Exod.23.22"]["swete"]["text"]
        for phrase in self.d["prior_context"]["greek_repeat"]["shared_phrases"]:self.assertIn(phrase,g)
        self.assertNotIn("kingdom of priests",self.r["Exod.23.22"]["candidate"])
        self.assertIn("he will bless",self.r["Exod.23.25"]["candidate"])
    def test_inheritance_timing(self):
        self.assertIn("not drive them out before you in one year",self.r["Exod.23.29"]["candidate"])
        self.assertIn("land become desolate",self.r["Exod.23.29"]["candidate"])
        self.assertIn("Little by little",self.r["Exod.23.30"]["candidate"])
        self.assertIn("until you are fruitful",self.r["Exod.23.30"]["candidate"])
    def test_ratification(self):
        self.assertIn("we will do",self.r["Exod.24.3"]["candidate"])
        self.assertIn("Moses wrote",self.r["Exod.24.4"]["candidate"])
        self.assertIn("half of the blood",self.r["Exod.24.6"]["candidate"])
        self.assertIn("book of the covenant",self.r["Exod.24.7"]["candidate"])
        self.assertIn("we will do and hear",self.r["Exod.24.7"]["candidate"])
        self.assertIn("blood of the covenant",self.r["Exod.24.8"]["candidate"])
        self.assertIn("concerning all these words",self.r["Exod.24.8"]["candidate"])
    def test_perception(self):
        self.assertIn("They saw the God of Israel",self.r["Exod.24.10"]["candidate"])
        self.assertIn("εἶδον τὸν τόπον",self.r["Exod.24.10"]["swete"]["text"])
        self.assertIn("they beheld God",self.r["Exod.24.11"]["candidate"])
        self.assertIn("ὤφθησαν ἐν τῷ τόπῳ",self.r["Exod.24.11"]["swete"]["text"])
        self.assertIn("appearance of the glory",self.r["Exod.24.17"]["candidate"])
    def test_delegation_and_ascent(self):
        self.assertIn("Moses alone",self.r["Exod.24.2"]["candidate"])
        self.assertIn("Aaron and Hur are with you",self.r["Exod.24.14"]["candidate"])
        self.assertEqual(self.r["Exod.24.15"]["status"],"O")
        self.assertIn("Μωυσῆς καὶ Ἰησοῦς",self.r["Exod.24.15"]["swete"]["text"])
    def test_reception(self):
        self.assertIn("αἷμα τῆς διαθήκης",self.nt["Heb 9:20"]["joined_text"])
        self.assertIn("τὸ βιβλίον καὶ πάντα τὸν λαὸν",self.nt["Heb 9:19"]["joined_text"])
        self.assertIn("σχεδὸν",self.nt["Heb 9:22"]["joined_text"])
        self.assertIn("διαθήκης νέας μεσίτῃ",self.nt["Heb 12:24"]["joined_text"])
        self.assertEqual(len(self.d["reception_edges"]),6)
    def test_formal(self):
        s=(e.ROOT/"formal/RestitutionCovenantRatification.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),41)
        self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
        self.assertEqual([x["theorem"] for x in self.d["formal_mapping"]],re.findall(r"^theorem (\w+)",s,re.M))
