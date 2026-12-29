import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,covenant_renewal_bridge as b
class TestCovenantRenewal(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_scope(self):
  p=jcs.read('evidence/genesis-26-28-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(103,121,152,13))
 def test_distinctions(self):
  d={r[0]:r for c in (26,27,28) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.26.3':'establish the oath','Gen.26.5':'because Abraham listened','Gen.26.10':'brought guilt','Gen.26.28':'make a covenant','Gen.27.22':"voice is Jacob's voice",'Gen.27.35':'with deceit','Gen.27.36':'my birthright','Gen.28.4':'blessing of Abraham','Gen.28.12':'messengers of God','Gen.28.15':'I will not leave you','Gen.28.20':'If God is with me'}.items():self.assertIn(phrase,d[ref][1])
  for ref in ('Gen.26.4','Gen.27.39','Gen.28.13','Gen.28.21'):self.assertTrue(d[ref][3])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
