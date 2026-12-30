import unittest,re
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import covenant_protection_sacrifice as v
class CovenantProtectionSacrifice(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],76)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],300)
  self.assertEqual(self.d['metrics']['greek_selected'],70)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.21.9','Gen.21.31','Gen.22.14'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.20.6','Gen.21.12','Gen.21.13','Gen.22.13','20.02.21','19.11.19'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('2820','3173','5254','8478','6711'):
   self.assertTrue(self.d['inventory'][k])
 def test_swete_absences(self):
  absent={k for k,v in self.d["diagnostic_witnesses"].items() if v.get("status")=="NATIVE_LABEL_ABSENT"}
  self.assertEqual(absent,{"Swete:01-gen.tsv.31.48","Swete:01-gen.tsv.31.50","Swete:01-gen.tsv.31.52"})
  self.assertTrue(all("text_sha256" not in self.d["diagnostic_witnesses"][k] for k in absent))
 def test_pair_names(self):
  a=(v.ROOT/'formal/CovenantProtectionSacrifice.lean').read_text()
  b=(v.ROOT/'formal/Covenant_Protection_Sacrifice.thy').read_text()
  self.assertEqual(set(re.findall(r'^theorem (\w+)',a,re.M)),set(re.findall(r'^lemma (\w+)',b,re.M)))
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),19)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertNotRegex(b,r'\b(sorry|oops|axiomatization)\b')
