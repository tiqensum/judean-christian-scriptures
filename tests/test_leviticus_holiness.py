import sys,unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import leviticus_holiness as m
class TestHoliness(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],75)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],27)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],56)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),53)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),53)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_verse_11_21_variant(self):
  x=self.row('Lev.11.21');self.assertEqual(x['status'],'O')
  self.assertTrue(any(t.get('type')=='x-ketiv' and m.norm(t['text'])=='לא' for t in x['hebrew']['tokens']))
  self.assertTrue(any(m.norm(y['text'])=='לו' for v in x['hebrew']['variant_notes'] for y in v['readings']))
 def test_verse_10_14_distinct(self):
  x=self.row('Lev.10.14');self.assertEqual(x['status'],'O');self.assertIn('clean place',x['candidate']);self.assertIn('holy place',x['basis_and_alternatives'])
 def test_verse_12_4_distinct(self):
  x=self.row('Lev.12.4');self.assertIn('blood of purification',x['candidate']);self.assertIn('unclean blood',x['basis_and_alternatives'])
 def test_verse_10_20_moses(self):
  x=self.row('Lev.10.20');self.assertIn('Moses heard',x['candidate']);self.assertIn('without an additional divine oracle',x['basis_and_alternatives'])
 def test_prior_verse_reused(self):self.assertTrue(any(w.get('reuse')=='checkpoint 071' for f in self.d['formal_mapping'] for w in f['witnesses']))
 def test_nt_reception(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
if __name__=='__main__':unittest.main()
