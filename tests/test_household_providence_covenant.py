import unittest,re
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import household_providence_covenant as v
class HouseholdProvidenceCovenant(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],132)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],372)
  self.assertEqual(self.d['metrics']['greek_selected'],19)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.30.33','Gen.30.39','Gen.30.41','Gen.31.20','Gen.31.26'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],29)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.29.25','Gen.29.31','Gen.30.22','Gen.30.33','Gen.30.39','Gen.31.12','Gen.31.20','Gen.31.32','Gen.31.53','Gen.32.1','Josh.24.2','20.05.04'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('4909','7939','6666','8655','1589','6343'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  self.assertEqual({k for k,w in self.d['diagnostic_witnesses'].items() if w.get('status')=='NATIVE_LABEL_ABSENT'},{'Swete:01-gen.tsv.31.48','Swete:01-gen.tsv.31.50','Swete:01-gen.tsv.31.52'})
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT':self.assertNotIn('text_sha256',w)
 def test_lean_only(self):
  a=(v.ROOT/'formal/HouseholdProvidenceCovenant.lean').read_text()
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),25)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertFalse((v.ROOT/'formal/Household_Providence_Covenant.thy').exists())
