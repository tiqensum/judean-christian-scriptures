import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import exodus_reconciliation as m
BASE=m.ROOT/'_baseline' if (m.ROOT/'_baseline').exists() else m.ROOT
class ExodusReconciliation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=m.generate(BASE);cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_regeneration(self):self.assertEqual(m.OUT.read_text(),m.dump(self.d));self.assertEqual(m.DRAFT.read_text(),m.render(self.d))
 def test_coverage(self):self.assertEqual(len(self.rows),1213);self.assertEqual(self.d['metrics']['chapters'],40)
 def test_parent_hashes(self):self.assertEqual(self.d['parent_sha256'],m.EXPECTED_PARENT)
 def test_primary(self):self.assertEqual(self.d['metrics']['primary_pairs'],1161)
 def test_absent(self):self.assertEqual(self.d['metrics']['without_distinct_primary'],52)
 def test_native_count(self):self.assertEqual(len(set(self.d['native_swete_order'])),1165)
 def test_native_order(self):self.assertTrue(self.d['chapter_slice_order_differs']);self.assertEqual(self.d['cross_chapter_interleaving']['after_36.7'][0],'39.1a');self.assertEqual(len(self.d['cross_chapter_interleaving']['after_36.7']),31)
 def test_interleaving(self):self.assertIn('37.23-24',self.d['cross_chapter_interleaving']['after_36.38_before_36.34,36b'])
 def test_supplements(self):self.assertEqual(set(self.d['supplemental_native_labels']),{'25.34b','38.20b','39.1b','39.40b'})
 def test_revisions(self):self.assertEqual(len(self.d['overlay']),18);self.assertEqual(len({r['reference'] for r in self.d['overlay']}),17)
 def test_olah(self):self.assertIn('ascending offerings',self.rows['Exod.20.24']['candidate'])
 def test_shelamim(self):self.assertIn('well-being offerings',self.rows['Exod.32.6']['candidate'])
 def test_cover(self):self.assertIn('atonement-cover',self.rows['Exod.25.17']['candidate'])
 def test_unchanged_gate(self):self.assertEqual(self.d['metrics']['bounded_open'],423);self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
 def test_reception_gap(self):self.assertEqual(self.d['reception']['new_verses'],7);self.assertEqual(self.d['reception']['overlap_verses'],5);self.assertEqual(len(self.d['reception']['rows']),12)
 def test_nontheological_controls(self):self.assertEqual(self.d['metrics']['family_groups'],12);self.assertEqual(self.d['metrics']['family_checks'],65)
if __name__=='__main__':unittest.main()
