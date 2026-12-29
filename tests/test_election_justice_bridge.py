import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,election_justice_bridge as bridge
class TestElectionJusticeBridge(unittest.TestCase):
    def test_exact_regeneration(self):
        for path,expected in bridge.generate().items():
            self.assertEqual((jcs.ROOT/path).read_text(),expected)
    def test_scope(self):
        p=jcs.read('evidence/genesis-18-19-bridge.json')
        self.assertEqual(len(p['draft_sha256']),71)
        self.assertEqual(len(p['anchors']),52)
        self.assertEqual(len(p['correspondence']),81)
        self.assertEqual(len(p['phrase_checks']),8)
        self.assertEqual(p['counts'],{'hebrew_context_verses':308,'swete_verses':221,'nt_tagged_verses':345,'nt_word_rows':5549,'nt_gospel_verse_rows':10})
    def test_purpose_and_judgment(self):
        d={r[0]:r[1] for ch in (18,19) for r in jcs.drafts_for(ch)}
        self.assertIn('I have known him, in order that',d['Gen.18.19'])
        self.assertIn('righteousness and justice, in order that',d['Gen.18.19'])
        self.assertIn('judge of all the earth not do justice',d['Gen.18.25'])
        self.assertIn('if not, I will know',d['Gen.18.21'])
        self.assertIn('on account of the ten',d['Gen.18.32'])
        self.assertIn('YHWH’s compassion',d['Gen.19.16'])
        self.assertIn('keeping my life alive',d['Gen.19.19'])
        self.assertIn('God remembered Abraham',d['Gen.19.29'])
        self.assertEqual(len(jcs.release_errors(jcs.validate())),1173)
