import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs,genesis_promise_bridge as bridge
class TestGenesisPromiseBridge(unittest.TestCase):
    def test_exact_regeneration(self):
        for path, expected in bridge.generate().items():
            self.assertEqual((jcs.ROOT/path).read_text(encoding="utf-8"),expected)
    def test_scope_and_gate(self):
        p=jcs.read(bridge.OUTPUT)
        self.assertEqual(len(p["draft_sha256"]),63)
        self.assertEqual(len(p["anchors"]),15)
        self.assertEqual(len(p["correspondence"]),20)
        self.assertEqual(len(p["reception_phrase_checks"]),12)
        d={r[0]:r[1] for ch in (13,14,15) for r in jcs.drafts_for(ch)}
        self.assertIn("to you and to your offspring",d["Gen.13.15"])
        self.assertIn("he gave him",d["Gen.14.20"])
        self.assertIn("the people",d["Gen.14.21"])
        self.assertIn("he reckoned it to him",d["Gen.15.6"])
        self.assertIn("four hundred years",d["Gen.15.13"])
        self.assertIn("you will be buried",d["Gen.15.15"])
        self.assertIn("fourth generation",d["Gen.15.16"])
        self.assertIn("I have given",d["Gen.15.18"])
        self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
