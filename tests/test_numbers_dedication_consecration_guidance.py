import unittest,sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_dedication_consecration_guidance as m
class NumbersDedicationConsecrationGuidance(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['service_arithmetic'];cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_ledger_replay(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-dedication-consecration-guidance.json').read_text())
 def test_draft_replay(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-7-9-candidate.md').read_text())
 def test_registry_replay(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_all_rows(self):self.assertEqual(len(self.rows),138)
 def test_chapter_counts(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (7,8,9)],[89,26,23])
 def test_pair_counts(self):self.assertEqual(self.d['metrics']['paired_rows'],138)
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],33)
 def test_wagons(self):self.assertEqual(sum(self.a['wagons']),6)
 def test_oxen(self):self.assertEqual(sum(self.a['oxen']),12)
 def test_per_wagon(self):self.assertEqual(self.a['oxen'],[2*x for x in self.a['wagons']])
 def test_kohath(self):self.assertEqual(self.a['wagons'][0],0)
 def test_silver(self):self.assertEqual(self.a['silver_total'],2400)
 def test_gold(self):self.assertEqual(self.a['gold_total'],120)
 def test_goat_omissions(self):
  for v in (29,41):
   r=self.rows[f'Num.7.{v}'];self.assertEqual(r['status'],'O');self.assertNotIn(m.norm('τραγους'),m.norm(r['swete']['text']))
 def test_swete_goat_total(self):self.assertEqual(self.a['swete_explicit_wellbeing_goats'],50)
 def test_swete_goat_gap(self):self.assertEqual(self.a['swete_stated_wellbeing_goats']-self.a['swete_explicit_wellbeing_goats'],10)
 def test_stated_goats(self):self.assertIn(m.norm('τραγοι εξηκοντα'),m.norm(self.rows['Num.7.88']['swete']['text']))
 def test_goat_count_other_days(self):
  for v in range(17,84,6):
   if v not in (29,41):self.assertIn(m.norm('τραγους πεντε'),m.norm(self.rows[f'Num.7.{v}']['swete']['text']))
 def test_age_entry(self):self.assertEqual(self.a['chapter8_entry'],25)
 def test_age_retirement(self):self.assertEqual(self.a['chapter8_retirement'],50)
 def test_age_scopes(self):self.assertNotEqual(self.a['chapter4_census_hebrew'][0],self.a['chapter8_entry'])
 def test_age_witness(self):self.assertEqual(self.a['chapter4_census_swete'][0],self.a['chapter8_entry'])
 def test_age_prior_maps(self):
  for x in self.d['formal_mapping']:
   if x['theorem'].startswith('age'):self.assertEqual(x['prior_evidence']['reference'],'Num.4.3')
 def test_np_person(self):self.assertIn('dead human person',self.rows['Num.9.6']['candidate'])
 def test_appointment(self):self.assertIn('second month',self.rows['Num.9.11']['candidate'])
 def test_no_omission_excuse(self):self.assertIn('clean',self.rows['Num.9.13']['candidate'])
 def test_cloud_no_duration_command(self):self.assertIn('when it rose',self.rows['Num.9.22']['candidate'])
 def test_control_coverage(self):self.assertEqual(self.d['metrics']['source_controls'],187)
 def test_formal_count(self):self.assertEqual(self.d['metrics']['formal_theorems'],62)
 def test_nt_count(self):self.assertEqual(self.d['metrics']['nt_reception_verses'],18)
 def test_release_gate(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
