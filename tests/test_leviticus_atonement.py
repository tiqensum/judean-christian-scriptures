import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import leviticus_atonement as m
class TestAtonementBloodLife(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],80)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],32)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],68)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),55)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),55)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_azazel_unresolved(self):
  x=self.row('Lev.16.8');self.assertEqual(x['status'],'O');self.assertIn('identity',x['basis_and_alternatives'])
 def test_live_goat_atonement(self):
  x=self.row('Lev.16.10');self.assertIn('alive before YHWH',x['candidate']);self.assertIn('atonement over it',x['candidate'])
 def test_distinct_targets(self):
  x=self.row('Lev.16.33');self.assertIn('altar',x['candidate']);self.assertIn('priests',x['candidate'])
 def test_ketiv_qere(self):
  x=self.row('Lev.16.21');self.assertTrue(any(t.get('type')=='x-ketiv' for t in x['hebrew']['tokens']))
  self.assertTrue(any(r['attributes'].get('type')=='x-qere' for v in x['hebrew']['variant_notes'] for r in v['readings']))
 def test_month_day_variant(self):
  x=self.row('Lev.16.29');self.assertIn('tenth',x['candidate']);self.assertIn('omits the tenth day',x['basis_and_alternatives'])
 def test_blood_life_variants(self):
  x=self.row('Lev.17.11');self.assertEqual(x['status'],'O')
  self.assertIn('in the blood',x['candidate']);self.assertIn('in place of life',x['basis_and_alternatives'])
 def test_priors(self):
  self.assertEqual([r['reference'] for r in self.d['prior_context']],['Lev.5.11','Lev.5.13','Lev.14.53','Lev.15.31'])
 def test_leviticus_18_life_scope(self):
  x=self.row('Lev.18.5');self.assertIn('live by them',x['candidate'])
  self.assertIn('No automatic eternal life inference',x['basis_and_alternatives'])
 def test_nt_reception(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
 def test_sequence_properties(self):
  names={x['theorem'] for x in self.d['formal_mapping']}
  self.assertTrue({'every_step_advances','every_step_preserves_completed_targets','dispatch_requires_confession_immediately'}<=names)
if __name__=='__main__':unittest.main()
