import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import leviticus_appointed_times as m
class TestAppointedTimesEquitableLaw(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],100)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],38)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],76)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),54)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),54)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_sunset_and_entitlement(self):
  self.assertIn('bathed',self.row('Lev.22.6')['candidate'])
  self.assertIn('it is his food',self.row('Lev.22.7')['candidate'])
 def test_offering_exception(self):
  x=self.row('Lev.22.23');self.assertEqual(x['status'],'O')
  self.assertIn('voluntary offering',x['candidate']);self.assertIn('slaughter for yourself',x['basis_and_alternatives'])
 def test_wave_anchor(self):
  x=self.row('Lev.23.11');self.assertEqual(x['status'],'O')
  self.assertIn('after the sabbath',x['candidate']);self.assertIn('after the first',x['basis_and_alternatives'])
 def test_count(self):self.assertIn('fifty days',self.row('Lev.23.16')['candidate'])
 def test_work_scope(self):
  self.assertIn('no work',self.row('Lev.23.3')['candidate'])
  self.assertIn('no service work',self.row('Lev.23.21')['candidate'])
 def test_evening_boundary(self):self.assertIn('from evening to evening',self.row('Lev.23.32')['candidate'])
 def test_bread_variant(self):self.assertIn('adds salt',self.row('Lev.24.7')['basis_and_alternatives'])
 def test_animal_clause(self):
  x=self.row('Lev.24.21');self.assertEqual(x['status'],'O');self.assertIn('omits animal restitution',x['basis_and_alternatives'])
 def test_one_judgment(self):self.assertIn('alike for the sojourner and the native',self.row('Lev.24.22')['candidate'])
 def test_nt_reception(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
 def test_native_notes(self):self.assertEqual(self.d['metrics']['native_notes'],1)
 def test_formal_distinctions(self):
  names={x['theorem'] for x in self.d['formal_mapping']}
  self.assertTrue({'restoration_requires_both','restitution_six_for_five','age_criterion_monotone','edition_specific_exception','one_rule_for_resident_and_native'}<=names)
if __name__=='__main__':unittest.main()
