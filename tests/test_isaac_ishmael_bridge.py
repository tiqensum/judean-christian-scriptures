import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,isaac_ishmael_bridge as bridge
class TestIsaacIshmaelBridge(unittest.TestCase):
    def test_exact_regeneration(self):
        for path,expected in bridge.generate().items():
            self.assertEqual((jcs.ROOT/path).read_text(),expected)
    def test_scope(self):
        p=jcs.read('evidence/genesis-16-17-bridge.json')
        self.assertEqual(len(p['draft_sha256']),43)
        self.assertEqual(len(p['anchors']),30)
        self.assertEqual(len(p['correspondence']),52)
        self.assertEqual(p['nestle_context_verses'],258)
        self.assertEqual(p['nestle_context_words'],4057)
    def test_distinctions(self):
        d={r[0]:r[1] for ch in (16,17) for r in jcs.drafts_for(ch)}
        self.assertIn('your offspring',d['Gen.16.10'])
        self.assertIn('a sign of the covenant',d['Gen.17.11'])
        self.assertIn('not of your offspring',d['Gen.17.12'])
        self.assertIn('I have blessed him',d['Gen.17.20'])
        self.assertIn('with Isaac',d['Gen.17.21'])
        self.assertIn('Ishmael his son were circumcised',d['Gen.17.26'])
        self.assertEqual(len(jcs.release_errors(jcs.validate())),1291)
