import unittest,re
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import covenant_election_bethel as v
class CovenantElectionBethel(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],103)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],350)
  self.assertEqual(self.d['metrics']['greek_selected'],44)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.26.19','Gen.27.39','Gen.28.21'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],13)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.26.5','Gen.27.19','Gen.27.35','Gen.27.39','Gen.28.4','Gen.28.12','Gen.28.21','06.09.12','19.12.16','04.01.51','05.07.48'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('1288','2233','5315','4820','5551','4397'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT':self.assertNotIn('text_sha256',w)
 def test_pair_names(self):
  a=(v.ROOT/'formal/CovenantElectionBethel.lean').read_text()
  b=(v.ROOT/'formal/Covenant_Election_Bethel.thy').read_text()
  self.assertEqual(set(re.findall(r'^theorem (\w+)',a,re.M)),set(re.findall(r'^lemma (\w+)',b,re.M)))
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),23)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertNotRegex(b,r'\b(sorry|oops|axiomatization)\b')
