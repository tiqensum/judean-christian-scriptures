import unittest,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import bethel_succession_joseph as v
class BethelSuccessionJoseph(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],108)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],377)
  self.assertEqual(self.d['metrics']['greek_selected'],20)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.36.6','Gen.37.4','Gen.37.33'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],32)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.35.7','Gen.35.18','Gen.35.22','Gen.36.24','Gen.37.11','Gen.37.32','Gen.37.33','Gen.38.25','Gen.38.26','Gen.45.5','Gen.50.20','1Chr.5.1','1Chr.5.2'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('5315','5234','7965','1060','7706','6951','3222','7585'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  self.assertEqual({k for k,w in self.d['diagnostic_witnesses'].items() if w.get('status')=='NATIVE_LABEL_ABSENT'},set())
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT': self.assertNotIn('text_sha256',w)
 def test_lean_only(self):
  a=(v.ROOT/'formal/BethelSuccessionJoseph.lean').read_text()
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),27)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertFalse((v.ROOT/'formal/Bethel_Succession_Joseph.thy').exists())
