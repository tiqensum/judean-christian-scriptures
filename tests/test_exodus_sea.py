import json,sys,re,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_sea as e
class ExodusSea(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate(); cls.r={x["reference"]:x for x in cls.d["decisions"]}; cls.t=cls.d["hardening_attributions"]
        cls.nt={x["reference"]:x for x in cls.d["nt_reception_witnesses"]}
    def test_reproducibility(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        for k,v in {"draft_verses":80,"reviewed":80,"hebrew_rows":80,"greek_rows":80,"hardening_attributions":5,"source_controls":39,"psalm_pairs":10,"nt_reception_rows":30,"nt_exact_reuse":6}.items(): self.assertEqual(self.d["metrics"][k],v)
        self.assertEqual(len(self.r),80)
        self.assertTrue(all(x["hebrew"]["native_reference"]==x["swete"]["native_reference"] for x in self.r.values()))
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
    def test_firstborn(self):
        self.assertIn("It is mine",self.r["Exod.13.2"]["candidate"])
        self.assertIn("break its neck",self.r["Exod.13.13"]["candidate"])
        self.assertIn("λυτρώσῃ αὐτό",self.r["Exod.13.13"]["swete"]["text"])
        self.assertIn("every firstborn of my sons I redeem",self.r["Exod.13.15"]["candidate"])
        self.assertEqual(self.r["Exod.13.13"]["status"],"O")
    def test_route_witness(self):
        self.assertIn("return to Egypt",self.r["Exod.13.17"]["candidate"])
        self.assertIn("equipped",self.r["Exod.13.18"]["candidate"])
        self.assertIn("πέμπτῃ δὲ γενεᾷ",self.r["Exod.13.18"]["swete"]["text"])
        self.assertIn("Joseph's bones",self.r["Exod.13.19"]["candidate"])
    def test_hardening(self):
        self.assertEqual([x["reference"] for x in self.t if x["hebrew_root"]=="qashah"],["Exod.13.15"])
        self.assertEqual([x["reference"] for x in self.t if x["hebrew_root"]=="haphak"],["Exod.14.5"])
        self.assertEqual([x["reference"] for x in self.t if x["mode"]=="narration" and x["grammatical_subject"]=="yhwh"],["Exod.14.8"])
        self.assertIn("καὶ τῶν θεραπόντων αὐτοῦ",self.r["Exod.14.8"]["swete"]["text"])
    def test_instructions(self):
        self.assertIn("Stand firm",self.r["Exod.14.13"]["candidate"])
        self.assertIn("go forward",self.r["Exod.14.15"]["candidate"])
        self.assertIn("messenger of God",self.r["Exod.14.19"]["candidate"])
        self.assertIn("pillar of cloud moved",self.r["Exod.14.19"]["candidate"])
    def test_crossing_variants(self):
        self.assertIn("east wind",self.r["Exod.14.21"]["candidate"])
        self.assertIn("ἀνέμῳ νότῳ",self.r["Exod.14.21"]["swete"]["text"])
        self.assertIn("removed the wheels",self.r["Exod.14.25"]["candidate"])
        self.assertIn("συνέδησεν τοὺς ἄξονας",self.r["Exod.14.25"]["swete"]["text"])
        self.assertIn("that had entered",self.r["Exod.14.28"]["candidate"])
    def test_agency_and_later_response(self):
        self.assertIn("in YHWH and in Moses his servant",self.r["Exod.14.31"]["candidate"])
        self.assertIn("murmured against Moses",self.r["Exod.15.24"]["candidate"])
        ps={x["reference"]:x for x in self.d["psalm_reception_witnesses"]}
        self.assertEqual(ps["Ps.106.12"]["swete"]["native_reference"],"105.12")
        self.assertIn("ἐπίστευσαν",ps["Ps.106.12"]["swete"]["text"])
        self.assertIn("ἐπελάθοντο",ps["Ps.106.13"]["swete"]["text"])
    def test_song_variant_and_poetry(self):
        self.assertIn("Yah",self.r["Exod.15.2"]["candidate"])
        self.assertIn("breath of your nostrils",self.r["Exod.15.8"]["candidate"])
        self.assertIn("my appetite",self.r["Exod.15.9"]["candidate"].lower())
        self.assertIn("steadfast love",self.r["Exod.15.13"]["candidate"])
        self.assertIn("δικαιοσύνῃ",self.r["Exod.15.13"]["swete"]["text"])
        self.assertIn("prophetess",self.r["Exod.15.20"]["candidate"])
    def test_reception(self):
        self.assertIn("διανοῖγον μήτραν",self.nt["Luke.2.23"]["text"])
        self.assertIn("Πίστει διέβησαν",self.nt["Heb.11.29"]["text"])
        self.assertIn("πάντες",self.nt["1Cor.10.1"]["text"])
        self.assertIn("πλείοσιν",self.nt["1Cor.10.5"]["text"])
        self.assertIn("ᾠδὴν Μωϋσέως",self.nt["Rev.15.3"]["text"])
    def test_condition_scope(self):
        self.assertIn("diseases I put upon Egypt",self.r["Exod.15.26"]["candidate"])
        self.assertIn("If you will truly listen",self.r["Exod.15.26"]["candidate"])
    def test_formal_surface(self):
        s=(e.ROOT/"formal/SeaConsecrationAgency.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),27)
        self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
