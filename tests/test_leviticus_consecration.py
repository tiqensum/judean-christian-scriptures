import sys,unittest,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import leviticus_consecration as m
class TestConsecration(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate()
 def test_coverage(self):self.assertEqual(self.d['metrics']['draft_verses'],98)
 def test_one_to_one(self):self.assertEqual(self.d['alignment']['mapping'],{x:x for x in m.EXPECTED})
 def test_reproducible(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d))
 def test_render(self):self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_release(self):self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],35)
 def test_source_controls(self):self.assertEqual(self.d['metrics']['source_controls'],44)
 def test_formal_scope(self):
  self.assertEqual(len(self.d['formal_mapping']),40)
  self.assertEqual(len({x['theorem'] for x in self.d['formal_mapping']}),40)
 def test_source_hashes(self):
  for n,h in m.PINS.items():self.assertEqual(m.sha((m.S/n).read_bytes()),h)
 def test_candidate_hashes(self):
  for x in self.d['decisions']:self.assertEqual(m.sha(x['candidate'].encode()),x['candidate_sha256'])
 def test_editions_not_collapsed(self):
  x=next(x for x in self.d['decisions'] if x['reference']=='Lev.9.7')
  self.assertEqual(x['status'],'O')
  self.assertIn('household',x['basis_and_alternatives'])
  self.assertIn('people',x['candidate'])
 def test_nephesh_and_reckoning(self):
  for ref in ('Lev.7.18','Lev.7.20','Lev.7.27'):
   x=next(x for x in self.d['decisions'] if x['reference']==ref)
   self.assertIn('person',x['candidate'])
   self.assertEqual(x['status'],'O')
 def test_nt_reception(self):
  self.assertEqual(list(self.d['reception_witnesses']),['Heb 7:26','Heb 7:27','Heb 7:28'])
 def test_no_approval(self):self.assertEqual(self.d['human_approved'],0)
if __name__=='__main__':unittest.main()
