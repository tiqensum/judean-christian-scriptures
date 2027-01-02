import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_authority_mediation_inheritance as m
class NumbersAuthorityMediationInheritance(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_ledger(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-authority-mediation-inheritance.json').read_text())
 def test_draft(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-16-18-candidate.md').read_text())
 def test_registry(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_pairs(self):self.assertEqual(self.d['metrics']['paired_rows'],95)
 def test_chapters(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (16,17,18)],[35,28,32])
 def test_greek_counts(self):self.assertEqual([sum(x.startswith(f'{c}.') for x in self.d['alignment']['displayed_swete_order']) for c in (16,17,18)],[50,13,32])
 def test_alignment_bijective(self):self.assertEqual(len(set(m.MAP.values())),95);self.assertEqual(list(m.MAP.values()),m.GREEK_EXPECTED)
 def test_17_1(self):self.assertEqual(self.rows['Num.17.1']['swete']['displayed_reference'],'16.36')
 def test_17_15(self):self.assertEqual(self.rows['Num.17.15']['swete']['displayed_reference'],'16.50')
 def test_17_16(self):self.assertEqual(self.rows['Num.17.16']['swete']['displayed_reference'],'17.1')
 def test_17_28(self):self.assertEqual(self.rows['Num.17.28']['swete']['displayed_reference'],'17.13')
 def test_18_identity(self):self.assertEqual(self.rows['Num.18.1']['swete']['displayed_reference'],'18.1')
 def test_open(self):self.assertEqual(self.d['metrics']['bounded_open'],33)
 def test_holiness_claim(self):self.assertIn('all of them, are holy',self.rows['Num.16.3']['candidate']);self.assertEqual(self.rows['Num.16.3']['status'],'O')
 def test_priesthood_distinction(self):self.assertIn('seek the priesthood also',self.rows['Num.16.10']['candidate'])
 def test_burden_divergence(self):
  r=self.rows['Num.18.1'];self.assertIn(m.norm('עון המקדש'),m.norm(r['hebrew']['text']));self.assertIn(m.norm('απαρχας των αγιων'),m.norm(r['swete']['text']))
 def test_ruach(self):self.assertTrue(all('7307' in t['lemma'].split('/') for t in self.a['ruach']['current']['tokens']));self.assertEqual(self.a['ruach']['current']['reference'],'Num.16.22')
 def test_ruach_prior(self):self.assertEqual(self.a['ruach']['caleb_context']['reference'],'Num.14.24')
 def test_intercession_question(self):self.assertIn('shall one man sin',self.rows['Num.16.22']['candidate'])
 def test_sacred_object(self):self.assertIn('became holy',self.rows['Num.17.3']['candidate']);self.assertIn('not of Aaron',self.rows['Num.17.5']['candidate'])
 def test_kaphar(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['kaphar_3722']],['04o84','04FvS'])
 def test_mediation(self):self.assertIn('made atonement',self.rows['Num.17.12']['candidate']);self.assertIn('the plague was stopped',self.rows['Num.17.13']['candidate'])
 def test_staffs(self):self.assertEqual(self.a['staffs']['named_count'],12);self.assertTrue(self.a['staffs']['aaron_among']);self.assertFalse(self.a['staffs']['other_individual_results_reported'])
 def test_almonds(self):self.assertIn('almonds',self.rows['Num.17.23']['candidate'])
 def test_incense_formal(self):
  a=next(x for x in self.d['formal_mapping'] if x['theorem']=='no_action_only_authorization')
  self.assertTrue({'Num.16.17','Num.17.12','Num.17.5'}.issubset(set(a['source_references'])));self.assertIn('prior_evidence',a)
 def test_redemption(self):
  a=self.a['redemption'];self.assertTrue(a['human'] and a['unclean_animal']);self.assertFalse(a['cattle_sheep_goat']);self.assertEqual(a['shekels']*a['gerahs_per_shekel'],100)
 def test_portions(self):
  self.assertIn('every male',self.rows['Num.18.10']['candidate']);self.assertIn('your daughters',self.rows['Num.18.11']['candidate'])
 def test_salt(self):self.assertIn('covenant of salt',self.rows['Num.18.19']['candidate'])
 def test_inheritance(self):self.assertTrue(self.a['inheritance']['land_share_denied_both']);self.assertNotEqual(self.a['inheritance']['aaron'],self.a['inheritance']['levites'])
 def test_tithe(self):
  u=self.a['inheritance']['scaled_units'];self.assertEqual(10*u['priest_share'],u['levite_receipt']);self.assertEqual(100*u['priest_share'],u['whole']);self.assertEqual(u['priest_share']+u['levite_remainder'],u['levite_receipt'])
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],84)
 def test_formal(self):self.assertEqual(self.d['metrics']['formal_theorems'],45)
 def test_nt(self):self.assertEqual(self.d['metrics']['nt_reception_verses'],19);self.assertTrue({'Heb.9.4','Jude.1.11','2Tim.2.19'}.issubset(self.d['reception_witnesses']))
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
