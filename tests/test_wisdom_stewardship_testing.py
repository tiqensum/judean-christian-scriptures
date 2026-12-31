import unittest,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import wisdom_stewardship_testing as v
class WisdomStewardshipTesting(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],129)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],395)
  self.assertEqual(self.d['metrics']['greek_selected'],41)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.41.16','Gen.41.34','Gen.42.7','Gen.42.8','Gen.43.33'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],39)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.41.8','Gen.41.16','Gen.41.32','Gen.41.34','Gen.41.38','Gen.41.54','Gen.42.7','Gen.42.16','Gen.42.25','Gen.43.9','Gen.43.12','Gen.43.22','Gen.43.23','Gen.43.33','Exod.31.3','1Chr.5.1','Gen.47.24'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('7307','2567','5234','974','6148','7356','7965','1062'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  self.assertEqual({k for k,w in self.d['diagnostic_witnesses'].items() if w.get('status')=='NATIVE_LABEL_ABSENT'},set())
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT': self.assertNotIn('text_sha256',w)
 def test_lean_only(self):
  a=(v.ROOT/'formal/WisdomStewardshipTesting.lean').read_text()
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),30)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertFalse((v.ROOT/'formal/Wisdom_Stewardship_Testing.thy').exists())