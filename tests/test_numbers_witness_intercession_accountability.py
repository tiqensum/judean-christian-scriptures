import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_witness_intercession_accountability as m
class NumbersWitnessIntercessionAccountability(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_ledger_replay(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-witness-intercession-accountability.json').read_text())
 def test_draft_replay(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-13-15-candidate.md').read_text())
 def test_registry_replay(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_pairs(self):self.assertEqual(self.d['metrics']['paired_rows'],119)
 def test_chapters(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (13,14,15)],[33,45,41])
 def test_open(self):self.assertEqual(self.d['metrics']['bounded_open'],43)
 def test_count_partition(self):self.assertEqual(self.a['named_survivors']+self.a['other_representatives'],self.a['spy_count'])
 def test_opposed_feasibility(self):
  self.assertIn('surely are able',self.rows['Num.13.30']['candidate'])
  self.assertIn('not able',self.rows['Num.13.31']['candidate'])
 def test_observation_binding(self):
  x=next(x for x in self.d['formal_mapping'] if x['theorem']=='no_deterministic_observation_only_feasibility')
  self.assertIn('Num.13.27',x['source_references']);self.assertIn('Num.13.31',x['source_references'])
 def test_nephilim_genesis_token(self):self.assertEqual(self.a['nephilim']['genesis_token']['id'],'01Z3e')
 def test_nephilim_numbers_tokens(self):self.assertEqual([x['id'] for x in self.a['nephilim']['numbers']['tokens']],['04NXX','048so'])
 def test_nephilim_greek(self):self.assertIn(m.norm('γιγαντες'),m.norm(self.a['nephilim']['genesis_swete_text']))
 def test_anak_omission(self):self.assertNotIn(m.norm('Εναχ'),m.norm(self.rows['Num.13.33']['swete']['text']))
 def test_estimates(self):
  self.assertIn('our own eyes',self.rows['Num.13.33']['candidate']);self.assertIn('their eyes',self.rows['Num.13.33']['candidate'])
 def test_pardon_and_consequence(self):self.assertTrue(self.a['pardon_with_consequence'])
 def test_pardon_request(self):self.assertIn('pardon',self.rows['Num.14.19']['candidate'])
 def test_pardon_declared(self):self.assertIn('I have pardoned',self.rows['Num.14.20']['candidate'])
 def test_child_override(self):self.assertIn('I will bring them in',self.rows['Num.14.31']['candidate'])
 def test_forty_years(self):self.assertEqual((self.a['days'],self.a['years']),(40,40))
 def test_ruach_linked(self):self.assertEqual(self.a['ruach']['current']['tokens'][0]['id'],'04Gh3')
 def test_ruach_scope(self):self.assertIn('wholehearted following',self.a['ruach']['scope'])
 def test_presumption(self):self.assertIn('Do not go up',self.rows['Num.14.42']['candidate']);self.assertIn('presumed',self.rows['Num.14.44']['candidate'])
 def test_offering_quantities(self):self.assertEqual(self.a['offerings_units']['flour_tenths'],[1,2,3]);self.assertEqual(self.a['offerings_units']['oil_twelfths'],[3,4,6])
 def test_wine_omission(self):self.assertIsNone(self.a['offerings_units']['swete_explicit_wine_twelfths'][2]);self.assertNotIn(m.norm('οινον'),m.norm(self.rows['Num.15.10']['swete']['text']))
 def test_individual_pardon_omission(self):self.assertNotIn(m.norm('αφεθ'),m.norm(self.rows['Num.15.28']['swete']['text']))
 def test_inadvertence_and_high_hand(self):
  self.assertIn('inadvertently',self.rows['Num.15.27']['candidate']);self.assertIn('high hand',self.rows['Num.15.30']['candidate'])
 def test_nephesh_token_roles(self):self.assertEqual(len(self.a['nephesh_5315']),4)
 def test_outside_camp_variant(self):
  self.assertNotIn(m.norm('εξω της παρεμβολης'),m.norm(self.rows['Num.15.35']['swete']['text']))
  self.assertIn(m.norm('εξω της παρεμβολης'),m.norm(self.rows['Num.15.36']['swete']['text']))
 def test_detained(self):self.assertIn('had not been specified',self.rows['Num.15.34']['candidate'])
 def test_tur_lexeme(self):
  self.assertEqual(self.a['explore_8446'][-1]['reference'],'Num.15.39')
  self.assertEqual(self.a['explore_8446'][-1]['tokens'][0]['id'],'04wgp')
  for r in self.a['explore_8446']:
   self.assertTrue(all('8446' in t['lemma'].split('/') for t in r['tokens']))
 def test_remembrance_order(self):
  t=self.rows['Num.15.39']['candidate'];self.assertLess(t.index('see'),t.index('remember'));self.assertLess(t.index('remember'),t.index('do them'))
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],94)
 def test_formal(self):self.assertEqual(self.d['metrics']['formal_theorems'],56)
 def test_nt(self):self.assertEqual(self.d['metrics']['nt_reception_verses'],30)
 def test_variant_note(self):self.assertEqual(self.d['metrics']['native_variant_notes'],1)
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
