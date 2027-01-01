import sys,unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import leviticus_examination as m
class TestExamination(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],149)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],39)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],54)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),54)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),54)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_confinement_divergence(self):
  x=self.row('Lev.13.11');self.assertEqual(x['status'],'O')
  self.assertIn('shall not confine',x['candidate']);self.assertIn('positively',x['basis_and_alternatives'])
 def test_hair_divergence(self):
  x=self.row('Lev.13.31');self.assertEqual(x['status'],'O');self.assertIn('no black hair',x['candidate']);self.assertIn('no yellow hair',x['basis_and_alternatives'])
 def test_house_divergence(self):
  x=self.row('Lev.14.39');self.assertEqual(x['status'],'O');self.assertIn('has spread',x['candidate']);self.assertIn('negative',x['basis_and_alternatives'])
 def test_house_atonement(self):self.assertIn('atonement for the house',self.row('Lev.14.53')['candidate'])
 def test_restoration_stages(self):
  self.assertIn('has healed',self.row('Lev.14.3')['candidate']);self.assertIn('outside his tent seven days',self.row('Lev.14.8')['candidate'])
 def test_mixed_signs_unresolved(self):
  self.assertIn('white_hair_alone_unresolved',{f['theorem'] for f in self.d['formal_mapping']})
 def test_discharge_variant(self):
  self.assertIn('touches them',self.row('Lev.15.27')['candidate']);self.assertIn('Greek her',self.row('Lev.15.27')['basis_and_alternatives'])
 def test_nt_reception(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
if __name__=='__main__':unittest.main()
