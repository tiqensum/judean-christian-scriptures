import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,formation_providence_bridge as b
class TestFormationProvidence(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_scope(self):
  p=jcs.read('evidence/genesis-29-31-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(132,174,208,17))
  self.assertEqual(set(p['swete_alignment_exceptions']),{'Gen.31.48','Gen.31.50','Gen.31.52','Gen.32.1'})
 def test_distinctions(self):
  d={r[0]:r for c in (29,30,31) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.29.25':'Why have you deceived me','Gen.29.27':'Complete the week','Gen.29.31':'Leah was unloved','Gen.30.5':'Bilhah conceived','Gen.30.17':'God heard Leah','Gen.30.22':'God remembered Rachel','Gen.30.33':'My righteousness will answer','Gen.31.3':'I will be with you','Gen.31.19':'Rachel stole','Gen.31.32':'Jacob did not know','Gen.31.41':'fourteen years','Gen.31.52':'for harm'}.items():self.assertIn(phrase,d[ref][1])
  for ref in ('Gen.29.17','Gen.29.31','Gen.30.8','Gen.30.27','Gen.31.13','Gen.31.53'):self.assertTrue(d[ref][3])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1012)
