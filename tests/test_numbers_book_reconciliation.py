import unittest,sys,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_boundaries_refuge_inheritance as end
import reconcile_numbers as rec
class NumbersBookReconciliationTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.final=end.generate();cls.book=rec.generate()
 def test_final_ledger_replay(self):
  self.assertEqual(end.dump(self.final),(ROOT/'evidence/numbers-boundaries-refuge-inheritance.json').read_text())
 def test_book_replay(self):
  self.assertEqual(rec.dump(self.book),(ROOT/'evidence/numbers-reconciliation.json').read_text())
 def test_preview_replay(self):
  self.assertEqual(rec.render(self.book),(ROOT/'translation/numbers-reconciliation-preview.md').read_text())
 def test_scope(self):
  m=self.book['metrics'];self.assertEqual((m['chapters'],m['draft_verses'],m['distinct_greek_rows'],m['source_files_rehashed']),(36,1289,1288,60))
 def test_native_alignment(self):
  self.assertEqual(self.book['native_alignment_duplicates'],{'26.1':['Num.25.19','Num.26.1']})
 def test_reversible_overlay(self):
  for o in self.book['overlay']:
   old=o['candidate']
   for change in reversed(o['changes']):
    self.assertEqual(old.count(change['new']),change['count'])
    old=old.replace(change['new'],change['old'])
   self.assertEqual(old,o['prior_candidate'])
   self.assertEqual(hashlib.sha256(old.encode()).hexdigest(),o['prior_sha256'])
 def test_open_register(self):
  self.assertEqual(len(self.book['open_register']),453);self.assertEqual(self.book['release'],'BLOCKED')
  self.assertEqual(len({r['reference'] for r in self.book['open_register']}),453)
 def test_judgment_scope(self):
  c=self.final['constraints']['judgment']
  self.assertTrue(c['one_witness_insufficient']);self.assertTrue(c['plural_witnesses_not_automatic_verdict'])
  self.assertEqual(c['ransom_prohibitions'],['guilty death','early return'])
 def test_cities(self):
  c=self.final['constraints']['cities'];self.assertEqual(c['refuge']+c['other'],c['total']);self.assertEqual(c['west']+c['east'],c['refuge']);self.assertNotEqual(c['wall_outward_hebrew'],c['wall_outward_swete'])
 def test_daughters(self):
  i=self.final['constraints']['inheritance'];self.assertEqual(set(i['hebrew_order']),set(i['swete_order']));self.assertNotEqual(i['hebrew_order'],i['swete_order']);self.assertTrue(i['inheritance_retained'])
 def test_formal_scope(self):
  self.assertEqual(self.final['metrics']['formal_theorems'],50);self.assertEqual(len(self.book['formal_mapping']),20)
 def test_family_and_reception(self):
  self.assertEqual(len(self.book['families']),11);self.assertEqual(self.book['metrics']['distinct_nt_reception_verses'],177)
if __name__=='__main__':unittest.main()
