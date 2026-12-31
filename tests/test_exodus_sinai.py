import json,sys,re,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import exodus_sinai as e
class ExodusSinai(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=e.generate(); cls.r={x["reference"]:x for x in cls.d["decisions"]}
        cls.nt={x["reference"]:x for x in cls.d["nt_reception_witnesses"]}
    def test_reproducibility(self):
        self.assertEqual(json.loads(e.OUT.read_text()),self.d)
        self.assertEqual(e.DRAFT.read_text(),e.render(self.d))
        self.assertEqual(json.loads(e.REGISTRY.read_text()),e.registry())
    def test_scope(self):
        for k,v in {"draft_verses":88,"reviewed":88,"bounded_open":25,"hebrew_rows":88,"greek_rows":88,"shifted_labels":1,"reordered_groups":2,"source_controls":70,"nt_reception_verses":11,"nt_reception_tokens":178,"formal_theorems":38}.items(): self.assertEqual(self.d["metrics"][k],v)
    def test_native_alignment(self):
        a=self.d["alignment"]
        self.assertEqual(a["mapping"]["21.37"],"22.1")
        self.assertEqual(a["swete_native_order"][37:40],["20.14","20.15","20.13"])
        self.assertLess(a["swete_native_order"].index("21.17"),a["swete_native_order"].index("21.16"))
        self.assertEqual(self.r["Exod.21.37"]["swete"]["native_reference"],"22.1")
    def test_release(self):
        self.assertEqual(self.d["release"],"BLOCKED")
        self.assertEqual(self.d["human_approved"],0)
        self.assertTrue(all(x["release"]=="BLOCKED" for x in self.r.values()))
    def test_covenant(self):
        self.assertIn("brought you to myself",self.r["Exod.19.4"]["candidate"])
        self.assertIn("if you will truly listen",self.r["Exod.19.5"]["candidate"])
        self.assertIn("all the earth is mine",self.r["Exod.19.5"]["candidate"])
        self.assertIn("kingdom of priests",self.r["Exod.19.6"]["candidate"])
        self.assertIn("βασίλειον ἱεράτευμα",self.r["Exod.19.6"]["swete"]["text"])
        self.assertIn("we will do",self.r["Exod.19.8"]["candidate"])
    def test_boundary(self):
        self.assertEqual(self.r["Exod.19.13"]["status"],"O")
        self.assertIn("ram's horn is drawn out",self.r["Exod.19.13"]["candidate"])
        self.assertIn("ἡ νεφέλη ἀπέλθῃ",self.r["Exod.19.13"]["swete"]["text"])
        self.assertIn("priests who approach",self.r["Exod.19.22"]["candidate"])
        self.assertIn("you and Aaron",self.r["Exod.19.24"]["candidate"])
        self.assertIn("priests and the people must not break through",self.r["Exod.19.24"]["candidate"])
    def test_allegiance(self):
        self.assertIn("house of slavery",self.r["Exod.20.2"]["candidate"])
        self.assertIn("before me",self.r["Exod.20.3"]["candidate"])
        self.assertIn("of those who hate me",self.r["Exod.20.5"]["candidate"])
        self.assertIn("steadfast love to thousands",self.r["Exod.20.6"]["candidate"])
        self.assertIn("bear the name",self.r["Exod.20.7"]["candidate"])
    def test_rest_scope(self):
        s=self.r["Exod.20.10"]["candidate"]
        for a in ("son","daughter","male slave","female slave","livestock","sojourner"): self.assertIn(a,s)
        self.assertIn("the sea",self.r["Exod.20.11"]["candidate"])
    def test_commands(self):
        self.assertEqual(self.r["Exod.20.13"]["candidate"],"You shall not murder.")
        self.assertEqual(self.r["Exod.20.14"]["candidate"],"You shall not commit adultery.")
        self.assertEqual(self.r["Exod.20.15"]["candidate"],"You shall not steal.")
        self.assertIn("false witness",self.r["Exod.20.16"]["candidate"])
        self.assertLess(self.r["Exod.20.17"]["candidate"].index("house"),self.r["Exod.20.17"]["candidate"].index("wife"))
    def test_fear(self):
        self.assertIn("lest we die",self.r["Exod.20.19"]["candidate"])
        s=self.r["Exod.20.20"]["candidate"]
        for a in ("Do not be afraid","test you","fear of him","do not sin"): self.assertIn(a,s)
    def test_release_rules(self):
        self.assertIn("seventh he shall go out free",self.r["Exod.21.2"]["candidate"])
        self.assertIn("belong to her master",self.r["Exod.21.4"]["candidate"])
        self.assertEqual(self.r["Exod.21.6"]["status"],"O")
        self.assertIn("κριτήριον τοῦ θεοῦ",self.r["Exod.21.6"]["swete"]["text"])
        self.assertIn("food, her clothing or her marital due",self.r["Exod.21.10"]["candidate"])
        self.assertIn("without payment",self.r["Exod.21.11"]["candidate"])
    def test_intent_and_healing(self):
        self.assertIn("did not lie in wait",self.r["Exod.21.13"]["candidate"])
        self.assertIn("by treachery",self.r["Exod.21.14"]["candidate"])
        self.assertIn("lost time",self.r["Exod.21.19"]["candidate"])
        self.assertIn("provide for his healing",self.r["Exod.21.19"]["candidate"])
        self.assertIn("he is his silver",self.r["Exod.21.21"]["candidate"])
    def test_harm_vs_formation(self):
        a,b=self.r["Exod.21.22"],self.r["Exod.21.23"]
        self.assertEqual(a["status"],"O"); self.assertEqual(b["status"],"O")
        self.assertIn("no harm",a["candidate"]); self.assertIn("μὴ ἐξεικονισμένον",a["swete"]["text"])
        self.assertIn("harm occurs",b["candidate"]); self.assertIn("ἐξεικονισμένον ἦν",b["swete"]["text"])
        self.assertIn("life in place of life",b["candidate"])
    def test_injury_release(self):
        self.assertIn("send the slave out free",self.r["Exod.21.26"]["candidate"])
        self.assertIn("send the slave out free",self.r["Exod.21.27"]["candidate"])
    def test_owner_liability(self):
        self.assertIn("owner of the ox shall be clear",self.r["Exod.21.28"]["candidate"])
        self.assertIn("had been warned and did not restrain",self.r["Exod.21.29"]["candidate"])
        self.assertIn("If a ransom is imposed",self.r["Exod.21.30"]["candidate"])
        self.assertIn("thirty shekels",self.r["Exod.21.32"]["candidate"])
        self.assertIn("divide its silver",self.r["Exod.21.35"]["candidate"])
        self.assertIn("pay ox in place of ox",self.r["Exod.21.36"]["candidate"])
        self.assertIn("five cattle",self.r["Exod.21.37"]["candidate"])
    def test_reception(self):
        self.assertIn("βασίλειον ἱεράτευμα",self.nt["1Pet 2:9"]["joined_text"])
        self.assertIn("βασιλείαν καὶ ἱερεῖς",self.nt["Rev 5:10"]["joined_text"])
        self.assertIn("θηρίον θίγῃ",self.nt["Heb 12:20"]["joined_text"])
        self.assertIn("διαθήκης νέας μεσίτῃ",self.nt["Heb 12:24"]["joined_text"])
        self.assertEqual(len(self.d["reception_edges"]),6)
    def test_formal(self):
        s=(e.ROOT/"formal/SinaiCovenantJudgment.lean").read_text()
        self.assertEqual(len(re.findall(r"^theorem ",s,re.M)),38)
        self.assertNotRegex(s,r"\b(sorry|admit|axiom)\b")
        self.assertEqual([x["theorem"] for x in self.d["formal_mapping"]],re.findall(r"^theorem (\w+)",s,re.M))
