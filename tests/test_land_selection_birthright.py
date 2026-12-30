import unittest,re
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import land_selection_birthright as v
class LandSelectionBirthright(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],121)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],319)
  self.assertEqual(self.d['metrics']['greek_selected'],36)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.24.57','Gen.25.27','Gen.25.30'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],17)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.23.20','05.07.05','05.07.16','Gen.24.8','Gen.24.58','Gen.25.8','Gen.25.23','Gen.25.34','06.09.12','19.12.16','1Chr.5.1'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('272','14','622','8535','1062','959'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT':self.assertNotIn('text_sha256',w)
 def test_pair_names(self):
  a=(v.ROOT/'formal/LandSelectionBirthright.lean').read_text()
  b=(v.ROOT/'formal/Land_Selection_Birthright.thy').read_text()
  self.assertEqual(set(re.findall(r'^theorem (\w+)',a,re.M)),set(re.findall(r'^lemma (\w+)',b,re.M)))
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),23)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertNotRegex(b,r'\b(sorry|oops|axiomatization)\b')
