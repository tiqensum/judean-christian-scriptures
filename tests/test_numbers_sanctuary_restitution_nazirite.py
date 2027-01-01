import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import numbers_sanctuary_restitution_nazirite as m
class TestSanctuaryRestitutionNazirite(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def row(self,ref):return next(x for x in self.d['decisions'] if x['reference']==ref)
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],107)
 def test_alignment(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_registry(self):self.assertEqual((m.S/'registry.json').read_text(),m.dump(m.registry()))
 def test_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],49)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],91)
 def test_formal_mapping(self):self.assertEqual(len(self.d['formal_mapping']),59);self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),59)
 def test_no_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']));self.assertEqual(self.d['human_approved'],0)
 def test_ages(self):
  a=self.d['service_arithmetic'];self.assertEqual(a['hebrew_age'],[30,50]);self.assertEqual(a['swete_age'],[25,50])
  for r in a['age_references']:self.assertEqual(self.row('Num.'+r)['status'],'O')
 def test_service_arithmetic(self):
  a=self.d['service_arithmetic'];self.assertEqual(a['hebrew_sum'],a['stated_total_each']);self.assertEqual(a['swete_sum'],8080);self.assertEqual(a['swete_gap'],500)
 def test_census_predecessor(self):
  a=next(x for x in self.d['formal_mapping'] if x['theorem']=='census_not_transport_count');self.assertEqual(a['prior_evidence']['reference'],'Num.3.39')
 def test_restitution_predecessor(self):
  a=next(x for x in self.d['formal_mapping'] if x['theorem']=='reparation_fifth_agrees');self.assertEqual(a['prior_evidence']['reference'],'Lev.22.14')
 def test_custody(self):self.assertIn('finished covering',self.row('Num.4.15')['candidate']);self.assertIn('appoint each man',self.row('Num.4.19')['candidate'])
 def test_laver(self):self.assertIn('laver and base',self.row('Num.4.14')['basis_and_alternatives'])
 def test_camp_scope(self):self.assertIn('From male to female',self.row('Num.5.3')['candidate'])
 def test_repayment(self):self.assertIn('confess',self.row('Num.5.7')['candidate']);self.assertIn('its fifth',self.row('Num.5.7')['candidate']);self.assertIn('apart from the ram',self.row('Num.5.8')['candidate'])
 def test_jealousy_alternatives(self):
  x=self.row('Num.5.14')['candidate'];self.assertIn('she has become unclean',x);self.assertIn('she has not become unclean',x)
 def test_water_sequence_not_harmonized(self):
  self.assertEqual(self.row('Num.5.24')['status'],'O');self.assertIn('afterward',self.row('Num.5.26')['candidate'])
 def test_jealousy_outcome_conditional(self):
  self.assertIn('if she has become unclean',self.row('Num.5.27')['candidate']);self.assertIn('if the woman has not become unclean', self.row('Num.5.28')['candidate'])
 def test_nazirite_coverage(self):self.assertIn('man or woman',self.row('Num.6.2')['candidate'])
 def test_nazirite_reset(self):self.assertIn('former days shall fall away',self.row('Num.6.12')['candidate'])
 def test_wine_after(self):self.assertIn('Afterward the Nazirite may drink wine',self.row('Num.6.20')['candidate'])
 def test_blessing_roles(self):self.assertIn('Aaron and his sons',self.row('Num.6.23')['candidate']);self.assertIn('I will bless them',self.row('Num.6.27')['candidate'])
 def test_nt(self):self.assertEqual(list(self.d['reception_witnesses']),m.NT)
 def test_native_notes(self):self.assertEqual(self.d['metrics']['native_notes'],0)
if __name__=='__main__':unittest.main()
