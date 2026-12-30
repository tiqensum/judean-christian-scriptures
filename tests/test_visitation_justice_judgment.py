import unittest,re
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import visitation_justice_judgment as v
class VisitationJusticeJudgment(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],71)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],309)
  self.assertEqual(self.d['metrics']['greek_selected'],73)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.18.14','Gen.19.8','Gen.19.22'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_known_and_justice(self):
  for r in ('Gen.18.19','Amos.3.2','Jer.22.16'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('3045','6666','4941'):
   self.assertTrue(self.d['inventory'][k])
 def test_pair_names(self):
  a=(v.ROOT/'formal/VisitationJusticeJudgment.lean').read_text()
  b=(v.ROOT/'formal/Visitation_Justice_Judgment.thy').read_text()
  self.assertEqual(set(re.findall(r'^theorem (\w+)',a,re.M)),set(re.findall(r'^lemma (\w+)',b,re.M)))
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),16)
  self.assertNotRegex(a,r'\b(sorry|admit|axiom)\b')
  self.assertNotRegex(b,r'\b(sorry|oops|axiomatization)\b')
