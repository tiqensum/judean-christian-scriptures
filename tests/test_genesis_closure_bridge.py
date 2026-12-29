import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,genesis_closure_bridge as b
class GenesisClosureTests(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_scope(self):
  p=jcs.read('evidence/genesis-46-50-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(146,207,235,35))
  self.assertEqual(p['counts'],{'hebrew_context_verses':147,'swete_verses':460,'nt_tagged_verses':104,'nt_word_rows':1731,'nt_verse_rows':17})
  a={x['reference'] for x in p['anchors']}
  self.assertTrue({'Gen.46.27','Gen.47.31','Gen.48.5','Gen.49.10','Gen.50.20','Gen.50.26','Exod.13.19','Josh.24.32','1Chr.5.1','1Chr.5.2','2Sam.7.16','Heb 11:22','Rev 5:5'}<=a)
 def test_distinct_edition_counts_and_release_gate(self):
  d={r[0]:r for c in range(46,51) for r in jcs.drafts_for(c)}
  self.assertIn('sixty-six',d['Gen.46.26'][1]);self.assertIn('seventy',d['Gen.46.27'][1])
  self.assertIn('seventy-five',d['Gen.46.27'][2]);self.assertIn('staff',d['Gen.47.31'][2])
  self.assertGreaterEqual(len(d['Gen.49.10'][3]),3);self.assertIn('burial not resurrection or final national return',d['Gen.50.13'][2])
  self.assertIn('uncompleted future oath',d['Gen.50.26'][2])
  records=jcs.validate();self.assertEqual(len(records),1533);self.assertEqual(len(jcs.release_errors(records)),1533)
