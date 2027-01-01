import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import leviticus_offerings as m
BASE=m.ROOT/'_baseline' if (m.ROOT/'_baseline').exists() else m.ROOT
class LeviticusOfferings(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate(BASE);cls.rows={r['reference']:r for r in cls.d['decisions']};cls.formal={r['theorem']:r for r in cls.d['formal_mapping']}
 def row(self,r):return self.rows['Lev.'+r]
 def test_regeneration(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d));self.assertEqual(m.REG.read_text(),m.dump(m.registry()))
 def test_coverage(self):self.assertEqual(len(self.rows),50)
 def test_native_pairs(self):self.assertEqual(self.d['metrics']['paired_rows'],50)
 def test_tokens(self):self.assertEqual(self.d['metrics']['hebrew_word_elements'],701)
 def test_model(self):self.assertEqual(len(self.formal),43)
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],58)
 def test_transition(self):self.assertEqual(self.formal['calling_compatible_with_entry_denial']['source_references'],['Exod.40.35','Lev.1.1'])
 def test_ascending(self):self.assertIn('unblemished male',self.row('1.3')['candidate']);self.assertIn('to make atonement for him',self.row('1.4')['candidate'])
 def test_swete_1_4(self):self.assertIn('ἐξιλάσασθαι',self.row('1.4')['swete']['text'])
 def test_bird_variant(self):self.assertIn('wall',self.row('1.15')['candidate']);self.assertIn('βάσιν',self.row('1.15')['swete']['text'])
 def test_person(self):self.assertIn('person',self.row('2.1')['candidate']);self.assertIn('ψυχὴ',self.row('2.1')['swete']['text'])
 def test_memorial(self):self.assertIn('memorial portion',self.row('2.2')['candidate']);self.assertIn('for Aaron and his sons',self.row('2.3')['candidate'])
 def test_firstfruits(self):self.assertIn('shall not ascend',self.row('2.12')['candidate']);self.assertIn('firstfruits',self.row('2.14')['candidate'])
 def test_salt(self):self.assertIn('salt of the covenant',self.row('2.13')['candidate'])
 def test_wellbeing(self):self.assertIn('whether male or female',self.row('3.1')['candidate']);self.assertIn('σωτηρίου',self.row('3.1')['swete']['text'])
 def test_hand(self):self.assertIn('his hand',self.row('3.2')['candidate']);self.assertIn('χεῖρας',self.row('3.2')['swete']['text'])
 def test_tail(self):self.assertIn('fat tail',self.row('3.9')['candidate']);self.assertNotIn('tail',self.row('3.14')['candidate'])
 def test_food(self):self.assertIn('food',self.row('3.11')['candidate']);self.assertIn('ὀσμὴ',self.row('3.11')['swete']['text'])
 def test_reception(self):self.assertEqual(len(self.d['reception_witnesses']),4)
 def test_gate(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertEqual(self.d['metrics']['bounded_open'],17);self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
if __name__=='__main__':unittest.main()
