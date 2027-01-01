import sys,unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import reconcile_leviticus as r
import numbers_census_camp_levites as m
class TestLeviticusReconciliation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=r.generate()
 def test_native_rows(self):self.assertEqual(self.d['metrics']['native_verses'],859)
 def test_source_replay(self):self.assertEqual(self.d['metrics']['source_files_rehashed'],44)
 def test_immutable_base(self):self.assertEqual(r.sha(r.BASE.read_bytes()),r.BASE_SHA)
 def test_open_no_promotion(self):self.assertEqual(len(self.d['open_register']),279)
 def test_reversible_overlay(self):
  self.assertEqual(len(self.d['overlay']),20)
  for a in self.d['overlay']:
   x=a['candidate']
   for old,repl,anchor,n in reversed(a['changes']):
    self.assertEqual(x.count(repl),n);x=x.replace(repl,old)
   self.assertEqual(x,a['prior_candidate']);self.assertEqual(r.sha(x.encode()),a['prior_sha256'])
 def test_semantic_families(self):self.assertEqual(self.d['metrics']['semantic_families'],10);self.assertEqual(self.d['metrics']['semantic_anchors'],74)
 def test_formal_mapping(self):self.assertEqual(len(self.d['formal_mapping']),11)
 def test_reproducible(self):self.assertEqual(r.OUT.read_text(),r.dump(self.d));self.assertEqual(r.DRAFT.read_text(),r.render(self.d))
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED')
class TestNumbersCensusCampLevites(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate();cls.a=cls.d['census_arithmetic']
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],139)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_display_alignment(self):self.assertEqual(self.d['alignment']['displayed_mapping'],{x:x for x in m.EXPECTED})
 def test_content_alignment(self):
  a=self.d['alignment']['content_mapping'];self.assertEqual(a['1.25'],['1.37']);self.assertEqual(a['1.35'],['1.33']);self.assertEqual(a['1.10'],['1.9','1.10'])
 def test_content_coverage(self):self.assertEqual(set(y for ys in self.d['alignment']['content_mapping'].values() for y in ys),set(m.EXPECTED))
 def test_original_witness_retained(self):
  a=self.row('Num.1.35');self.assertEqual(a['swete']['displayed_reference'],'1.35');self.assertEqual(a['content_swete'][0]['displayed_reference'],'1.33')
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],45)
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],81)
 def test_formal_mapping(self):self.assertEqual(len(self.d['formal_mapping']),51)
 def test_candidate_hashes(self):
  for a in self.d['decisions']:self.assertEqual(m.sha(a['candidate'].encode()),a['candidate_sha256'])
 def test_no_release(self):self.assertTrue(all(a['release']=='BLOCKED' for a in self.d['decisions']));self.assertEqual(self.d['human_approved'],0)
 def test_hebrew_total(self):self.assertEqual(self.a['chapter1']['hebrew_sum'],603550)
 def test_greek_one_mismatch(self):self.assertEqual(self.a['chapter1']['swete_sum'],603650);self.assertNotEqual(self.a['chapter1']['swete_sum'],self.a['chapter1']['stated_each'])
 def test_greek_two_total_masks_subtotals(self):
  c=self.a['chapter2'];self.assertEqual(c['swete_sum'],c['stated_grand_each']);self.assertNotEqual(c['swete_camp_sums'],c['stated_camps_each'])
 def test_levite_totals(self):
  c=self.a['chapter3'];self.assertEqual((c['hebrew_sum'],c['swete_sum'],c['stated_levites_each']),(22300,22150,22000))
 def test_redemption_total(self):
  c=self.a['chapter3'];self.assertEqual(c['firstborn_each']-c['stated_levites_each'],273);self.assertEqual(c['named_excess_each']*c['shekels_each'],1365)
 def test_ages(self):
  self.assertIn('twenty years',self.row('Num.1.3')['candidate']);self.assertIn('one month',self.row('Num.3.15')['candidate'])
 def test_scope(self):self.assertIn('not registered',self.row('Num.1.47')['candidate'])
 def test_role_distinctions(self):
  self.assertIn('minister to him',self.row('Num.3.6')['candidate']);self.assertIn('priesthood',self.row('Num.3.10')['candidate'])
 def test_nt(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_variant(self):self.assertEqual(self.d['metrics']['native_variant_notes'],1)
if __name__=='__main__':unittest.main()
