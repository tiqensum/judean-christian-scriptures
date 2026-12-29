import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,foreknowledge_governance_bridge as b
class ForeknowledgeGovernanceTests(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_exact_scope(self):
  p=jcs.read('evidence/genesis-40-42-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(118,241,272,28))
  self.assertEqual(p['counts'],{'hebrew_context_verses':503,'swete_verses':709,'nt_tagged_verses':340,'nt_word_rows':5440,'nt_verse_rows':9})
  self.assertEqual(len(p['source_manifest']['pinned_parents']),3)
  a={x['reference'] for x in p['anchors']}
  for r in ('Gen.40.8','Gen.41.16','Gen.41.54','Gen.42.21','Gen.50.20','Dan.2.28','Num.11.25','Deut.18.22','1Chr.5.2','Jas 4:15','2Cor 7:10'):self.assertIn(r,a)
 def test_distinctions_and_release_gate(self):
  d={r[0]:r for c in (40,41,42) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.40.8':'interpretations belong to God','Gen.41.25':'dream is one','Gen.41.38':'spirit of God','Gen.41.40':'throne','Gen.42.21':'guilty','Gen.42.28':'God has done','Gen.42.38':'Sheol'}.items():self.assertIn(phrase,d[ref][1])
  self.assertIn('no loaves',d['Gen.41.54'][2])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1387)
