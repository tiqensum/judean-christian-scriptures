import json,sys,re,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_passover as e
class ExodusPassover(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate(); cls.r={x["reference"]:x for x in cls.d["decisions"]}; cls.t=cls.d["hardening_attributions"]
        cls.nt={x["reference"]:x for x in cls.d["nt_reception_witnesses"]}
    def test_reproducibility(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        for k,v in {"draft_verses":90,"reviewed":90,"hebrew_rows":90,"greek_rows":90,"hardening_attributions":6,"source_controls":33,"nt_reception_rows":15}.items(): self.assertEqual(self.d["metrics"][k],v)
        self.assertEqual(len(self.r),90)
        self.assertTrue(all(x["hebrew"]["native_reference"]==x["swete"]["native_reference"] for x in self.r.values()))
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
    def test_hardening_discourse(self):
        self.assertEqual([x["reference"] for x in self.t if x["mode"]=="retrospective"],["Exod.10.1"])
        self.assertEqual([x["reference"] for x in self.t if x["mode"]=="summary"],["Exod.11.10"])
        self.assertEqual([x["reference"] for x in self.t if x["mode"]=="narrated" and x["grammatical_subject"]=="yhwh"],["Exod.9.12","Exod.10.20","Exod.10.27"])
        self.assertEqual(self.t[1]["object_scope"],"pharaohHeartServantsAppended")
        self.assertEqual(self.t[2]["object_scope"],"pharaohAndServants")
        self.assertEqual(self.t[2]["hebrew_root"],"kabed")
    def test_release_offers(self):
        self.assertIn("Let the men go",self.r["Exod.10.11"]["candidate"])
        self.assertIn("herds must remain",self.r["Exod.10.24"]["candidate"])
        self.assertIn("not a hoof",self.r["Exod.10.26"]["candidate"])
        self.assertIn("both your flocks and your herds",self.r["Exod.12.32"]["candidate"])
    def test_ruach_witnesses(self):
        self.assertIn("east wind",self.r["Exod.10.13"]["candidate"])
        self.assertIn("ἄνεμον νότον",self.r["Exod.10.13"]["swete"]["text"])
        self.assertIn("sea wind",self.r["Exod.10.19"]["candidate"])
        self.assertIn("ἐρυθρὰν θάλασσαν",self.r["Exod.10.19"]["swete"]["text"])
    def test_passover_sign_and_protection(self):
        self.assertIn("blood shall be a sign",self.r["Exod.12.13"]["candidate"])
        self.assertIn("σκεπάσω",self.r["Exod.12.13"]["swete"]["text"])
        self.assertIn("until morning",self.r["Exod.12.22"]["candidate"])
        self.assertIn("will not permit the destroyer",self.r["Exod.12.23"]["candidate"])
        self.assertIn("rescued our houses",self.r["Exod.12.27"]["candidate"])
    def test_nephesh(self):
        self.assertIn("number of persons",self.r["Exod.12.4"]["candidate"])
        self.assertIn("ψυχῶν",self.r["Exod.12.4"]["swete"]["text"])
        self.assertIn("every person",self.r["Exod.12.16"]["candidate"])
        self.assertIn("that person shall be cut off",self.r["Exod.12.15"]["candidate"])
        self.assertIn("that person shall be cut off",self.r["Exod.12.19"]["candidate"])
    def test_membership(self):
        self.assertIn("mixed company",self.r["Exod.12.38"]["candidate"])
        self.assertIn("no foreigner",self.r["Exod.12.43"]["candidate"])
        self.assertIn("circumcised him",self.r["Exod.12.44"]["candidate"])
        self.assertIn("every male",self.r["Exod.12.48"]["candidate"])
        self.assertIn("as a native",self.r["Exod.12.48"]["candidate"])
        self.assertIn("One instruction",self.r["Exod.12.49"]["candidate"])
    def test_duration(self):
        self.assertEqual([x["years"] for x in self.d["duration_witnesses"]],[430,435,430])
        self.assertIn("Χανάαν",self.r["Exod.12.40"]["swete"]["text"])
        self.assertIn("τετρακόσια τριάκοντα πέντε",self.r["Exod.12.40"]["swete"]["text"])
        self.assertIn("four hundred thirty",self.r["Exod.12.40"]["candidate"])
        self.assertIn("τετρακόσια καὶ τριάκοντα",self.nt["Gal.3.17"]["text"])
        self.assertEqual(self.r["Exod.12.40"]["status"],"O")
    def test_reception(self):
        self.assertIn("πάσχα ἡμῶν ἐτύθη Χριστός",self.nt["1Cor.5.7"]["text"])
        self.assertIn("ὁ ὀλοθρεύων",self.nt["Heb.11.28"]["text"])
        self.assertIn("Ὀστοῦν οὐ συντριβήσεται",self.nt["John.19.36"]["text"])
        self.assertTrue(any(x["relation"]=="explicit Passover analogy" for x in self.d["reception_edges"]))
    def test_formal_surface(self):
        s=(e.ROOT/"formal/PassoverDeliverance.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),27)
        self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
