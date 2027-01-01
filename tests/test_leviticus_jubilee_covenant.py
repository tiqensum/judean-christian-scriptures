import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import leviticus_jubilee_covenant as m
import leviticus_coverage_077 as coverage
class TestJubileeCovenantValuation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],135)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],32)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],102)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),57)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),57)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_count(self):
  self.assertIn('forty-nine',self.row('Lev.25.8')['candidate']);self.assertIn('fiftieth',self.row('Lev.25.10')['candidate'])
 def test_food_rest(self):self.assertIn('eat its yield', self.row('Lev.25.12')['candidate'])
 def test_redemption_variants(self):
  self.assertIn("sixth year",self.row('Lev.25.28')['basis_and_alternatives'])
  x=self.row('Lev.25.30');self.assertEqual(x['status'],'O');self.assertIn('Qere',x['basis_and_alternatives'])
 def test_ancestral_walled_distinction(self):
  self.assertIn('not go out in the jubilee',self.row('Lev.25.30')['candidate'])
  self.assertIn('go out in the jubilee',self.row('Lev.25.31')['candidate'])
 def test_holder_independent_release(self):
  self.assertIn('he and his children', self.row('Lev.25.41')['candidate'])
  self.assertIn('he and his children', self.row('Lev.25.54')['candidate'])
 def test_historical_asymmetry(self):
  self.assertIn('permanently',self.row('Lev.25.46')['candidate'])
  self.assertIn('asymmetry',self.row('Lev.25.46')['basis_and_alternatives'])
 def test_dwelling_covenant(self):
  self.assertEqual(self.row('Lev.26.11')['status'],'O')
  self.assertIn('Greek covenant',self.row('Lev.26.11')['basis_and_alternatives'])
 def test_covenant_nonannulment(self):self.assertIn('break my covenant',self.row('Lev.26.44')['candidate'])
 def test_valuation_witness(self):
  self.assertIn('ten shekels',self.row('Lev.27.5')['candidate'])
  self.assertIn('fourteen',self.row('Lev.27.5')['basis_and_alternatives'])
 def test_means_exception(self):self.assertIn("vower's hand",self.row('Lev.27.8')['candidate'])
 def test_tithes(self):
  self.assertIn('fifth',self.row('Lev.27.31')['candidate'])
  self.assertIn('not be redeemed',self.row('Lev.27.33')['candidate'])
 def test_nt_reception(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
 def test_native_notes(self):self.assertEqual(self.d['metrics']['native_variant_notes'],1)
 def test_book_coverage(self):
  d=coverage.generate();self.assertEqual(d['native_verses'],859);self.assertEqual(d['unique_swete_rows'],859);self.assertEqual(coverage.OUT.read_text(),coverage.dump(d))
 def test_formal_distinctions(self):
  names={x['theorem'] for x in self.d['formal_mapping']}
  self.assertTrue({'field_and_walled_house_differ','holder_independent_release','escalation_requires_persistence','exile_not_annulment','valuation_disagreement','poor_means_adjusted','dedicated_field_cases_differ','tithe_redemption_depends_on_kind'}<=names)
if __name__=='__main__':unittest.main()
