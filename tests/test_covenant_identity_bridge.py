import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,covenant_identity_bridge as bridge
class CovenantIdentityTests(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in bridge.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_context_and_correspondence(self):
  p=jcs.read('evidence/genesis-35-36-bridge.json')
  self.assertEqual(len(p['draft_sha256']),72)
  self.assertEqual(len(p['anchors']),242)
  self.assertEqual(len(p['correspondence']),277)
  self.assertEqual(len(p['phrase_checks']),23)
  self.assertEqual(p['counts'],{'hebrew_context_verses':406,'swete_verses':959,'nt_tagged_verses':394,'nt_word_rows':6462,'nt_verse_rows':7})
  for r in ('Gen.35.18','Gen.35.26','Gen.36.24','Gen.36.31'):self.assertIn(r,p['draft_sha256'])
  self.assertIn('Gen.35.21',p['swete_alignment_exceptions'])
 def test_variants_and_release_gate(self):
  d={r[0]:r for c in (35,36) for r in jcs.drafts_for(c)}
  for r in ('Gen.35.7','Gen.35.18','Gen.36.24','Gen.36.26'):self.assertTrue(d[r][3],r)
  for r,phrase in [('Gen.35.26','Collective formula retained'),('Gen.36.31','Relative ordering'),('Gen.36.39','MT Hadar')]:self.assertIn(phrase,d[r][2])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
