import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,joseph_judah_bridge as b
class JosephJudahTests(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_exact_scope(self):
  p=jcs.read('evidence/genesis-37-39-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(89,211,249,25))
  self.assertEqual(p['counts'],{'hebrew_context_verses':442,'swete_verses':709,'nt_tagged_verses':391,'nt_word_rows':6378,'nt_verse_rows':13})
  self.assertEqual(len(p['source_manifest']['pinned_parents']),5)
  a={x['reference'] for x in p['anchors']}
  for r in ('Gen.37.28','Gen.38.26','Gen.39.9','Gen.50.20','Deut.19.15','Deut.25.5','Ruth.4.22','Ps.105.17','1Chr.5.2','Jas 1:13','Heb 4:15'):self.assertIn(r,a)
 def test_distinctions_and_release_gate(self):
  d={r[0]:r for c in (37,38,39) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.37.21':'take his life','Gen.37.32':'Please identify','Gen.37.35':'Sheol','Gen.38.25':'Please identify','Gen.38.26':'more righteous than I','Gen.39.9':'sin against God','Gen.39.12':'fled','Gen.39.21':'YHWH was with Joseph'}.items():self.assertIn(phrase,d[ref][1])
  for ref in ('Gen.37.3','Gen.37.28','Gen.37.36','Gen.38.2','Gen.38.21','Gen.38.26','Gen.39.9'):self.assertTrue(d[ref][3])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1387)
