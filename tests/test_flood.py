import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs, flood

class TestFlood(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c=jcs.corpus()
        cls.d=flood.make(cls.c)
    def test_reproducible_and_coverage(self):
        self.assertEqual(self.d,jcs.read(flood.OUTPUT))
        self.assertEqual(self.d["source_scope"],97)
        self.assertEqual(len(self.d["cases"]),8)
        self.assertEqual([w["rows"] for w in self.d["witnesses"]],[97,24])
    def test_scoped_verification(self):
        self.assertIn("blocked",self.d["state"])
        for case in self.d["cases"]:
            for a in case["translation_anchors"]:
                self.assertIn("candidate_sha256",a)
                self.assertEqual(a["token_ids"],[t["id"] for t in self.c[a["verse"]]["tokens"]])
            self.assertIn("blocked",case["verify"])
    def test_scope_counterexamples_and_timing(self):
        m=self.d["model_checks"]
        self.assertEqual(sum(x["excluded"] for x in m["promise_countermodels"]),3)
        self.assertEqual(m["conditional_reprieve_announcement_age"],480)
        self.assertEqual(m["year_level_noah_total"],950)
        self.assertEqual(set(m["month_difference_models"].values()),{147,150})
    def test_explicit_draft_boundaries(self):
        d={r[0]:r[1] for chapter in range(6,10) for r in jcs.drafts_for(chapter)}
        self.assertIn("sons of God",d["Gen.6.2"])
        self.assertIn("sons of God",d["Gen.6.4"])
        self.assertIn("120 years",d["Gen.6.3"])
        self.assertIn("its life, its blood",d["Gen.9.4"])
        self.assertIn("living being",d["Gen.9.10"])
        self.assertIn("Cursed be Canaan",d["Gen.9.25"])
        self.assertIn("may he dwell",d["Gen.9.27"])
