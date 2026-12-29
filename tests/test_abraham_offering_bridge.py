import sys,unittest,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,abraham_offering_bridge as b
class TestAbrahamOffering(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items(): self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_scope(self):
  p=jcs.read('evidence/genesis-20-22-bridge.json')
  self.assertEqual(len(p['draft_sha256']),76)
  self.assertEqual(len(p['anchors']),77)
  self.assertEqual(len(p['correspondence']),108)
  self.assertEqual(len(p['phrase_checks']),11)
 def test_distinctions(self):
  d={r[0]:r[1] for c in (20,21,22) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.20.6':'held you back','Gen.21.13':'your offspring','Gen.21.20':'God was with the boy','Gen.22.1':'tested','Gen.22.5':'return to you','Gen.22.12':'do not do anything to him','Gen.22.13':'instead of his son','Gen.22.18':'because you have listened'}.items():self.assertIn(phrase,d[ref])
