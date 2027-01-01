import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import leviticus_holiness_justice as m
class TestHolinessJusticePriesthood(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],88)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],41)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],72)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),55)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),55)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_love_parity(self):
  self.assertIn('as yourself',self.row('Lev.19.18')['candidate'])
  self.assertIn('as yourself',self.row('Lev.19.34')['candidate'])
 def test_provision_and_impartiality(self):
  self.assertIn('for the poor',self.row('Lev.19.10')['candidate'])
  self.assertIn('not favor the face of the poor',self.row('Lev.19.15')['candidate'])
 def test_witness_divergence_blood(self):
  x=self.row('Lev.19.26');self.assertEqual(x['status'],'O');self.assertIn('on the mountains',x['basis_and_alternatives'])
 def test_witness_divergence_acceptance(self):
  x=self.row('Lev.19.5');self.assertEqual(x['status'],'O');self.assertIn('your tenth',x['basis_and_alternatives'])
 def test_witness_divergence_baal(self):self.assertEqual(self.row('Lev.21.4')['status'],'O')
 def test_ritual_food_retained(self):
  self.assertIn('most holy things',self.row('Lev.21.22')['candidate'])
  self.assertIn('approach the altar',self.row('Lev.21.23')['candidate'])
 def test_ketiv_qere(self):
  x=self.row('Lev.21.5');self.assertTrue(any(t.get('type')=='x-ketiv' for t in x['hebrew']['tokens']))
  self.assertTrue(any(r['attributes'].get('type')=='x-qere' for v in x['hebrew']['variant_notes'] for r in v['readings']))
 def test_case_limits(self):self.assertIn('no inference of consent',self.row('Lev.19.20')['basis_and_alternatives'])
 def test_nt_reception(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
 def test_formal_distinctions(self):
  names={x['theorem'] for x in self.d['formal_mapping']}
  self.assertTrue({'provision_not_judicial_preference','love_scope_equal','role_matters_for_parent','service_restriction_not_food_exclusion','absence_of_condition_not_full_authorization'}<=names)
if __name__=='__main__':unittest.main()
