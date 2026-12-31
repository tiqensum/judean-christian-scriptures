import unittest,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import tamar_integrity_interpretation as v
class TamarIntegrityInterpretation(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],76)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],301)
  self.assertEqual(self.d['metrics']['greek_selected'],17)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.38.26','Gen.39.6','Gen.39.8','Gen.40.13','Gen.40.14','Gen.40.19'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],27)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.37.32','Gen.38.8','Gen.38.25','Gen.38.26','Gen.39.9','Gen.39.12','Gen.39.17','Gen.40.8','Gen.40.22','Deut.25.5','Dan.2.28','Gen.41.16'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('2992','5234','6948','2398','2617','6623','2142','7911'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  self.assertEqual({k for k,w in self.d['diagnostic_witnesses'].items() if w.get('status')=='NATIVE_LABEL_ABSENT'},set())
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT': self.assertNotIn('text_sha256',w)
 def test_lean_only(self):
  a=(v.ROOT/'formal/TamarIntegrityInterpretation.lean').read_text()
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),28)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertFalse((v.ROOT/'formal/Tamar_Integrity_Interpretation.thy').exists())