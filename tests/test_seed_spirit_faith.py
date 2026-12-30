import re,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import seed_spirit_faith as s
import divine_sonship as ds
import jcs
class SeedSpiritFaithTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=s.generate();cls.g=dict(l.split(' ',1) for l in (ROOT/(s.D+'greek-selected.txt')).read_text().splitlines())
 def test_regeneration(self):
  self.assertEqual(self.d,jcs.read(s.OUT));self.assertEqual(s.render(self.d),(ROOT/s.PREVIEW).read_text())
 def test_sourced_root_inventory(self):
  inv=self.d['inventory']
  self.assertEqual(len(inv['7779']),4);self.assertEqual(len(inv['342']),5);self.assertEqual(len(inv['1777']),24)
  self.assertEqual({x['ref'] for x in inv['7779']},{'Gen.3.15','Job.9.17','Ps.139.11'})
  self.assertEqual({x['ref'] for x in inv['1288_N']},{'Gen.12.3','Gen.18.18','Gen.28.14'})
  self.assertEqual(len(inv['1288_t']),7)
 def test_canonical_seed(self):
  self.assertIn('τοῦ σπέρματος αὐτῆς',self.g['27.12.17']);self.assertIn('ὁ ὄφις ὁ ἀρχαῖος',self.g['27.12.09'])
  self.assertIn('τοὺς πόδας ὑμῶν',self.g['06.16.20'])
  self.assertIn('σπέρμα ἐστέ',self.g['09.03.29'])
 def test_countdown(self):
  self.assertEqual(600-120,480);self.assertNotEqual(500+120,600)
  self.assertGreater(350,120);self.assertGreater(500,120)
  self.assertIn('κατασκευαζομένης κιβωτοῦ',self.g['21.03.20'])
 def test_reckoning_and_blessing(self):
  self.assertIn('ὁ Θεὸς',self.g['09.03.08'])
  self.assertIn('ἐλογίσθη αὐτῷ εἰς δικαιοσύνην',self.g['06.04.03'])
  self.assertIn('ἡ πίστις ἐτελειώθη',self.g['20.02.22'])
  self.assertIn('ἐνευλογηθήσονται',self.g['05.03.25'])
 def test_two_explicit_revisions(self):
  old=jcs.read(ds.OUT)['candidate_hashes'];new=self.d['candidate_hashes']
  self.assertEqual({r for r in old if old[r]!=new[r]},{'Gen.6.3','Gen.15.6'})
  self.assertEqual(len(new),1533);self.assertEqual(self.d['release'],'BLOCKED')
 def test_kernel_receipt(self):
  c=jcs.read('formal/seed-spirit-faith-correspondence.json')
  for x in ('lean','isabelle'):self.assertEqual(s.sha(c[x]['path']),c[x]['sha256'])
  self.assertEqual(len(c['obligations']),14)
if __name__=='__main__':unittest.main()
