import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_balaam_blessing_oracles as m
class NumbersBalaamBlessingOracles(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_ledger(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-balaam-blessing-oracles.json').read_text())
 def test_draft(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-22-24-candidate.md').read_text())
 def test_registry(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_pairs(self):self.assertEqual(self.d['metrics']['paired_rows'],96)
 def test_chapters(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (22,23,24)],[41,30,25])
 def test_alignment(self):self.assertEqual(m.MAP,{x:x for x in m.EXPECTED})
 def test_open(self):self.assertEqual(self.d['metrics']['bounded_open'],37)
 def test_initial_restriction(self):
  self.assertIn('shall not go',self.rows['Num.22.12']['candidate']);self.assertIn('shall not curse',self.rows['Num.22.12']['candidate'])
 def test_travel_condition(self):self.assertIn('If the men have come to call you',self.rows['Num.22.20']['candidate'])
 def test_anger_retained(self):self.assertIn("anger burned because he was going",self.rows['Num.22.22']['candidate'])
 def test_messenger_instruction(self):self.assertIn('only the word',self.rows['Num.22.35']['candidate'])
 def test_satan_tokens(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['satan_7854']['current']],['04DWM','04BkX'])
 def test_malakh_tokens(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['malakh_4397']['current']],['04mgu','04VNa','04XLS','04nbL'])
 def test_three_sight_reports(self):
  for ref in ['Num.22.23','Num.22.25','Num.22.27']:self.assertIn('donkey saw',self.rows[ref]['candidate'])
 def test_eyes_opened(self):self.assertIn("uncovered Balaam's eyes",self.rows['Num.22.31']['candidate'])
 def test_ignorance(self):self.assertIn('I did not know',self.rows['Num.22.34']['candidate'])
 def test_observer_binding(self):
  x=next(x for x in self.d['formal_mapping'] if x['theorem']=='no_encounter_only_sight')
  self.assertTrue({'Num.22.23','Num.22.31','Num.22.34'}.issubset(x['source_references']))
 def test_reward_constraint(self):self.assertIn('house full of silver and gold',self.rows['Num.24.13']['candidate']);self.assertIn('from my own heart',self.rows['Num.24.13']['candidate'])
 def test_nephesh(self):self.assertEqual(self.a['nephesh_5315']['current']['tokens'][0]['id'],'04i4G');self.assertIn('nephesh die',self.rows['Num.23.10']['candidate'])
 def test_ruach(self):self.assertEqual(self.a['ruach_7307']['current']['tokens'][0]['id'],'04gJw')
 def test_spirit_addition(self):
  r=self.rows['Num.23.6'];self.assertIn(m.norm('πνευμα θεου'),m.norm(r['swete']['text']));self.assertNotIn(m.norm('רוח'),m.norm(r['hebrew']['text']))
 def test_omen_distinction(self):
  self.assertTrue(all('5173' in t['lemma'].split('/') for x in self.a['omens']['omen'] for t in x['tokens']))
  self.assertTrue(all('5175' in t['lemma'].split('/') for x in self.a['omens']['prior_serpent'] for t in x['tokens']))
 def test_divination(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['omens']['divination']],['04PN6','04bjF'])
 def test_relenting_link(self):
  self.assertEqual(self.a['relenting']['genesis']['tokens'][0]['id'],'01jsC');self.assertEqual(self.a['relenting']['numbers']['tokens'][0]['id'],'04Cr7')
 def test_genesis_12_blessing(self):self.assertEqual([t['id'] for t in self.a['blessing_covenant']['genesis_12']['tokens']],['01gjo','01jvq','01kmi','01uRv','01YCW'])
 def test_genesis_27_blessing(self):self.assertEqual([t['id'] for t in self.a['blessing_covenant']['genesis_27']['tokens']],['01Ky7','017pW','01ubK','01weN'])
 def test_blessing_order(self):self.assertEqual([t['id'] for x in self.a['blessing_covenant']['numbers'] for t in x['tokens']],['04EQm','04yFC','04RjJ','04DoC'])
 def test_three_blessings(self):self.assertEqual(self.a['oracle_rounds']['reported_blessings'],3);self.assertIn('these three times',self.rows['Num.24.10']['candidate'])
 def test_quantities(self):self.assertEqual([self.a['oracle_rounds'][x] for x in ('altars_per_round','bulls_prepared_per_round','rams_prepared_per_round')],[7,7,7])
 def test_omens_abandoned(self):self.assertIn('did not go as time after time to meet omens',self.rows['Num.24.1']['candidate'])
 def test_agag_gog(self):
  r=self.rows['Num.24.7'];self.assertIn('Agag',r['candidate']);self.assertIn(m.norm('Γωγ'),m.norm(r['swete']['text']))
 def test_star_sceptre(self):
  r=self.rows['Num.24.17'];self.assertIn('star',r['candidate']);self.assertIn('sceptre',r['candidate']);self.assertIn(m.norm('ανθρωπος εξ Ισραηλ'),m.norm(r['swete']['text']))
 def test_sceptre_prior(self):self.assertEqual(self.a['royal_oracle']['genesis_49']['tokens'][0]['id'],'01ZcT');self.assertEqual(self.a['royal_oracle']['numbers_sceptre']['tokens'][0]['id'],'04Ay5')
 def test_lion_prior(self):
  a=self.a['royal_oracle'];self.assertIn('01nXF',[t['id'] for t in a['genesis_49_lion']['tokens']]);self.assertEqual([t['id'] for r in a['numbers_lion'] for t in r['tokens']],['04QHf','047ag','04kGL','04Aim','0478q'])
 def test_tribal_shevet(self):self.assertEqual(self.a['royal_oracle']['tribal_shevet']['tokens'][0]['id'],'04cKk')
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],86)
 def test_formal(self):self.assertEqual(self.d['metrics']['formal_theorems'],43)
 def test_nt(self):self.assertEqual(self.d['metrics']['nt_reception_verses'],15);self.assertTrue({'2Pet.2.15','2Pet.2.16','Jude.1.11','Rev.2.14','Rev.22.16'}.issubset(self.d['reception_witnesses']))
 def test_variant(self):self.assertEqual(self.d['metrics']['native_variant_notes'],1)
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
