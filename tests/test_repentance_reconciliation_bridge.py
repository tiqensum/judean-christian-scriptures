import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,repentance_reconciliation_bridge as b
class RepentanceReconciliationTests(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_exact_scope(self):
  p=jcs.read('evidence/genesis-43-45-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(96,231,259,29))
  self.assertEqual(p['counts'],{'hebrew_context_verses':353,'swete_verses':709,'nt_tagged_verses':347,'nt_word_rows':5750,'nt_verse_rows':9})
  self.assertEqual(len(p['source_manifest']['pinned_parents']),1)
  a={x['reference'] for x in p['anchors']}
  for r in ('Gen.43.9','Gen.44.2','Gen.44.16','Gen.44.33','Gen.45.5','Gen.45.27','Gen.50.20','Exod.32.33','Ezek.18.20','Heb 7:22','2Cor 7:10'):self.assertIn(r,a)
 def test_distinctions_and_release_gate(self):
  d={r[0]:r for c in (43,44,45) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.43.9':'surety','Gen.44.2':'silver cup','Gen.44.33':'instead of the young man','Gen.45.4':'whom you sold','Gen.45.5':'preserve life','Gen.45.27':'spirit of Jacob'}.items():self.assertIn(phrase,d[ref][1])
  self.assertIn('not actual completed transfer',d['Gen.44.33'][2])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
