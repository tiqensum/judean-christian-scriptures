import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import leviticus_purification as m
class PurificationReparation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.r={x['reference'][4:]:x for x in cls.d['decisions']};cls.t={x['theorem']:x for x in cls.d['formal_mapping']}
 def test_regeneration(self):
  self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d));self.assertEqual(m.REG.read_text(),m.dump(m.registry()))
 def test_coverage(self):self.assertEqual(len(self.r),84);self.assertEqual(list(self.r),m.EXPECTED)
 def test_native_counts(self):self.assertEqual([sum(x.startswith(str(c)+'.') for x in self.r) for c in (4,5,6)],[35,26,23])
 def test_shift_start(self):self.assertEqual(self.r['5.20']['swete']['displayed_reference'],'6.1')
 def test_shift_end(self):self.assertEqual(self.r['5.26']['swete']['displayed_reference'],'6.7')
 def test_priest_laws_shift(self):self.assertEqual(self.r['6.1']['swete']['displayed_reference'],'6.8');self.assertEqual(self.r['6.23']['swete']['displayed_reference'],'6.30')
 def test_one_to_one(self):self.assertEqual(len({r['swete']['displayed_reference'] for r in self.r.values()}),84)
 def test_no_editor_headings(self):self.assertTrue(all(not any('a'<=c.lower()<='z' for c in r['swete']['text']) for r in self.r.values()))
 def test_annotated_tokens(self):self.assertEqual(self.d['metrics']['hebrew_word_elements'],1275)
 def test_controls(self):self.assertEqual(len(self.d['source_controls']),88)
 def test_models(self):self.assertEqual(len(self.t),54)
 def test_priest_and_assembly(self):self.assertIn('young bull',self.r['4.3']['candidate']);self.assertIn('young bull',self.r['4.14']['candidate'])
 def test_ruler_individual(self):self.assertIn('male goat',self.r['4.23']['candidate']);self.assertIn('female goat',self.r['4.28']['candidate'])
 def test_inner_route(self):self.assertIn('incense',self.r['4.7']['candidate']);self.assertIn('seven times',self.r['4.6']['candidate'])
 def test_outer_route(self):self.assertIn('horns of the altar of the ascending offering',self.r['4.25']['candidate'])
 def test_confession(self):self.assertIn('confess',self.r['5.5']['candidate'])
 def test_asham_hattat(self):self.assertIn('due for his liability',self.r['5.6']['candidate']);self.assertIn('purification offering',self.r['5.6']['candidate']);self.assertIn('reparation offering',self.r['5.15']['candidate'])
 def test_greek_addition_5_6(self):
  self.assertNotIn(m.norm('ונסלח'),m.norm(self.r['5.6']['hebrew']['text']));self.assertIn(m.norm('ἀφεθήσεται'),m.norm(self.r['5.6']['swete']['text']));self.assertEqual(self.r['5.6']['status'],'O')
 def test_capacity(self):self.assertIn('means do not suffice',self.r['5.7']['candidate']);self.assertIn('means do not suffice',self.r['5.11']['candidate'])
 def test_bird_sequence(self):self.assertIn('first',self.r['5.8']['candidate']);self.assertIn('second',self.r['5.10']['candidate'])
 def test_flour_no_oil(self):self.assertIn('no oil',self.r['5.11']['candidate']);self.assertIn('no frankincense',self.r['5.11']['candidate'])
 def test_flour_no_own_blood(self):self.assertNotIn('blood',self.r['5.11']['candidate']+self.r['5.12']['candidate']);self.assertIn('fine flour',self.r['5.11']['candidate'])
 def test_flour_outcome(self):self.assertIn('make atonement',self.r['5.13']['candidate']);self.assertIn('forgiven',self.r['5.13']['candidate']);self.assertEqual(self.t['own_blood_not_universal_for_named_forgiveness']['source_references'],['Lev.5.11','Lev.5.12','Lev.5.13'])
 def test_holy_restitution(self):self.assertIn('add a fifth',self.r['5.16']['candidate']);self.assertIn('give it to the priest',self.r['5.16']['candidate'])
 def test_unknown_liability(self):self.assertIn('did not know',self.r['5.17']['candidate']);self.assertIn('incurs liability',self.r['5.17']['candidate'])
 def test_neighbor_restitution(self):self.assertIn('repay it in full',self.r['5.24']['candidate']);self.assertIn('add its fifth',self.r['5.24']['candidate']);self.assertIn('owner',self.r['5.24']['candidate'])
 def test_neighbor_divine_breach(self):self.assertIn('against YHWH',self.r['5.21']['candidate']);self.assertIn('neighbor',self.r['5.21']['candidate'])
 def test_ram_not_sufficient(self):self.assertEqual(self.t['neighbor_ram_not_enough']['source_references'],['Lev.5.23','Lev.5.24','Lev.5.25'])
 def test_grain_eating_difference(self):self.assertIn('shall eat',self.r['6.9']['candidate']);self.assertIn('shall not be eaten',self.r['6.16']['candidate'])
 def test_inner_blood_exception(self):self.assertIn('shall not be eaten',self.r['6.23']['candidate']);self.assertIn('shall be burned',self.r['6.23']['candidate'])
 def test_vessels(self):self.assertIn('shall be broken',self.r['6.21']['candidate']);self.assertIn('scoured and rinsed',self.r['6.21']['candidate'])
 def test_reception_almost(self):self.assertIn(m.norm('σχεδὸν'),m.norm(' '.join(self.d['reception_witnesses']['Heb.9.22'])))
 def test_reception_full(self):self.assertEqual(len(self.d['reception_witnesses']),14);self.assertEqual(sum(len(x) for x in self.d['reception_witnesses'].values()),219)
 def test_open_gate(self):self.assertEqual(self.d['metrics']['bounded_open'],18);self.assertTrue(all(r['release']=='BLOCKED' for r in self.r.values()))
if __name__=='__main__':unittest.main()
