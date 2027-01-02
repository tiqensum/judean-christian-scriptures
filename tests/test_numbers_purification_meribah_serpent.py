import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_purification_meribah_serpent as m
class NumbersPurificationMeribahSerpent(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_ledger(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-purification-meribah-serpent.json').read_text())
 def test_draft(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-19-21-candidate.md').read_text())
 def test_registry(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_pairs(self):self.assertEqual(self.d['metrics']['paired_rows'],86)
 def test_chapters(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (19,20,21)],[22,29,35])
 def test_alignment(self):self.assertEqual(m.MAP,{x:x for x in m.EXPECTED})
 def test_open(self):self.assertEqual(self.d['metrics']['bounded_open'],37)
 def test_heifer(self):self.assertIn('red heifer',self.rows['Num.19.2']['candidate'])
 def test_clean_place_variation(self):
  r=self.rows['Num.19.3'];self.assertNotIn(m.norm('מקום טהור'),m.norm(r['hebrew']['text']));self.assertIn(m.norm('τοπον καθαρον'),m.norm(r['swete']['text']))
 def test_finger_variation(self):
  r=self.rows['Num.19.4'];self.assertIn(m.norm('באצבעו'),m.norm(r['hebrew']['text']));self.assertNotIn('δακτυλ',m.norm(r['swete']['text']))
 def test_prior_materials(self):self.assertEqual([r['reference'] for r in self.a['purification']['prior_materials']],['Lev.14.4','Lev.14.5','Lev.14.6','Lev.14.7'])
 def test_collector(self):self.assertIn('A clean man',self.rows['Num.19.9']['candidate']);self.assertIn('unclean until evening',self.rows['Num.19.10']['candidate'])
 def test_niddah(self):self.assertEqual([x['reference'] for x in self.a['purification']['niddah']],['Num.19.9','Num.19.13','Num.19.20','Num.19.21'])
 def test_chat_at(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['purification']['chatat']],['045Fz','04nD3'])
 def test_nephesh_dead_and_accountable(self):self.assertEqual([x['id'] for x in self.a['nephesh_5315']['current'][1]['tokens']],['04Jdr','04bJ2'])
 def test_nephesh_idioms(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['nephesh_5315']['current'][-2:]],['04bme','049bH'])
 def test_two_days(self):self.assertEqual(self.a['purification']['days'],[3,7]);self.assertIn('third day and on the seventh day',self.rows['Num.19.19']['candidate'])
 def test_duration(self):self.assertEqual(self.a['purification']['corpse_days'],7);self.assertTrue(self.a['purification']['secondary_until_evening'])
 def test_evening_boundary(self):
  r=self.rows['Num.19.19'];self.assertIn('clean at evening',r['candidate']);self.assertIn(m.norm('ακαθαρτος εσται εως εσπερας'),m.norm(r['swete']['text']))
 def test_open_vessel(self):self.assertIn('no fastened cover',self.rows['Num.19.15']['candidate'])
 def test_speak(self):self.assertIn('speak to the rock',self.rows['Num.20.8']['candidate'])
 def test_struck(self):self.assertIn('struck the rock with his staff twice',self.rows['Num.20.11']['candidate'])
 def test_water_not_compliance(self):
  r=next(x for x in self.d['formal_mapping'] if x['theorem']=='no_water_only_compliance')
  self.assertTrue({'Num.20.8','Num.20.11','Num.20.12'}.issubset(r['source_references']));self.assertIn('Exod.17.6',[x['reference'] for x in r['prior_evidence']['witnesses']])
 def test_named_denial(self):self.assertEqual(self.a['rock']['meribah_entry_denied'],['Moses','Aaron']);self.assertIn('did not trust in me',self.rows['Num.20.12']['candidate'])
 def test_malakh_both(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['malakh_4397']],['04WkH','04Bo9'])
 def test_vestment_transfer(self):self.assertIn('clothed Eleazar',self.rows['Num.20.28']['candidate'])
 def test_passage_distinct(self):self.assertNotEqual(self.a['passage']['edom'],self.a['passage']['sihon'])
 def test_seraph(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['serpent']['seraph']],['04GNx','045KR'])
 def test_bronze(self):self.assertEqual([x['id'] for x in self.a['serpent']['bronze']['tokens']],['04vtD','04xXA'])
 def test_serpent_condition(self):self.assertIn('every bitten one who sees it shall live',self.rows['Num.21.8']['candidate'])
 def test_john_reception(self):
  r=next(x for x in self.d['formal_mapping'] if x['theorem']=='reception_condition_distinct')
  self.assertEqual(list(r['reception_witnesses']),['John.3.14','John.3.15'])
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],77)
 def test_formal(self):self.assertEqual(self.d['metrics']['formal_theorems'],48)
 def test_nt(self):self.assertEqual(self.d['metrics']['nt_reception_verses'],18);self.assertTrue({'Heb.9.13','John.3.14','John.3.15','1Cor.10.9'}.issubset(self.d['reception_witnesses']))
 def test_variant(self):self.assertEqual(self.d['metrics']['native_variant_notes'],1)
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
