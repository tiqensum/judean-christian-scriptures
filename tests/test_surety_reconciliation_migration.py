import unittest,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import surety_reconciliation_migration as v
class SuretyReconciliationMigration(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],96)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],271)
  self.assertEqual(self.d['metrics']['greek_selected'],43)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.44.16','Gen.45.22','Gen.46.32','Gen.46.34'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],42)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.44.2','Gen.44.12','Gen.44.16','Gen.44.30','Gen.44.32','Gen.44.33','Gen.45.4','Gen.45.5','Gen.45.8','Gen.45.22','Gen.45.27','Gen.46.4','Gen.46.20','Gen.46.22','Gen.46.27','Gen.50.20','Exod.1.5','Deut.10.22','05.07.14'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('7307','5315','6148','8478','5172','5771','7611','6413','4735','7971'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  self.assertEqual({k for k,w in self.d['diagnostic_witnesses'].items() if w.get('status')=='NATIVE_LABEL_ABSENT'},set())
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT': self.assertNotIn('text_sha256',w)
 def test_lean_only(self):
  a=(v.ROOT/'formal/SuretyReconciliationMigration.lean').read_text()
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),31)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertFalse((v.ROOT/'formal/Surety_Reconciliation_Migration.thy').exists())
 def test_edition_counts(self):
  import csv
  sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((v.ROOT/v.tc.SW).read_text().splitlines(),delimiter='\t')}
  for r,txt in [('Gen.46.22','δέκα ὀκτώ'),('Gen.46.26','ἑξήκοντα ἕξ'),('Gen.46.27','ἑβδομήκοντα πέντε'),('Gen.45.22','χρυσοῦς')]:
   self.assertIn(txt,sw[v.tc.native(r)])
  self.assertIn('ψυχαὶ ἐννέα',sw[v.tc.native('Gen.46.27')])
  d={x['reference']:x for x in self.d['decisions']}
  self.assertIn('fourteen persons',d['Gen.46.22']['after'])
  self.assertIn('sixty-six persons',d['Gen.46.26']['after'])
  self.assertIn('seventy',d['Gen.46.27']['after'])
  self.assertIn('three hundred in silver',d['Gen.45.22']['after'])
  for r in ('Gen.46.22','Gen.46.27','Gen.45.22'):self.assertEqual(d[r]['status'],'O')
