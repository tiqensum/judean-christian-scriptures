import unittest,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import inheritance_blessing_return as v
class InheritanceBlessingReturn(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=v.generate()
 def test_reproducible(self):
  self.assertEqual(v.jcs.read(v.OUT),self.d)
  self.assertEqual((v.ROOT/v.PREVIEW).read_text(),v.render(self.d))
 def test_scope(self):
  self.assertEqual(self.d['metrics']['reviewed'],112)
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['metrics']['hebrew_selected'],437)
  self.assertEqual(self.d['metrics']['greek_selected'],33)
 def test_revisions(self):
  self.assertEqual({x['reference'] for x in self.d['decisions'] if x['before']!=x['after']},{'Gen.48.15','Gen.48.21','Gen.49.15','Gen.50.24','Gen.50.25'})
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertEqual(self.d['metrics']['bounded_open'],53)
  self.assertTrue(all(x['release']=='BLOCKED' for x in self.d['decisions']))
  self.assertTrue(all(x['alternative'] for x in self.d['decisions'] if x['status']=='O'))
 def test_semantic_witnesses(self):
  for r in ('Gen.47.21','Gen.47.24','Gen.47.31','Gen.48.5','Gen.48.16','Gen.48.19','Gen.49.10','Gen.49.24','Gen.49.33','Gen.50.17','Gen.50.19','Gen.50.20','Gen.50.25','1Chr.5.1','Exod.3.16','Exod.13.19','Josh.24.32','19.11.21'):
   self.assertIn(r,self.d['diagnostic_witnesses'])
  for k in ('5315','4397','1350','6485','2803','7626','7886','6588','2403','8478','2549'):
   self.assertTrue(self.d['inventory'][k],k)
 def test_swete_absence_not_reconstructed(self):
  self.assertEqual({k for k,w in self.d['diagnostic_witnesses'].items() if w.get('status')=='NATIVE_LABEL_ABSENT'},set())
  for w in self.d['diagnostic_witnesses'].values():
   if w.get('status')=='NATIVE_LABEL_ABSENT': self.assertNotIn('text_sha256',w)
 def test_lean_only(self):
  a=(v.ROOT/'formal/InheritanceBlessingReturn.lean').read_text()
  self.assertEqual(len(re.findall(r'^theorem ',a,re.M)),36)
  self.assertNotRegex(re.sub(r'--[^\n]*','',a),r'\b(sorry|admit|axiom)\b')
  self.assertFalse((v.ROOT/'formal/Inheritance_Blessing_Return.thy').exists())

 def test_edition_differences(self):
  import csv
  sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((v.ROOT/v.tc.SW).read_text().splitlines(),delimiter='\t')}
  for r,txt in [('Gen.47.21','κατεδουλώσατο'),('Gen.47.31','ῥάβδου'),('Gen.49.10','τὰ ἀποκείμενα αὐτῷ'),('Gen.50.19','τοῦ γὰρ θεοῦ ἐγὼ εἰμί')]:
   self.assertIn(txt,sw[v.tc.native(r)])
  d={x['reference']:x for x in self.d['decisions']}
  for r in ('Gen.47.21','Gen.47.31','Gen.49.10','Gen.50.19'):self.assertEqual(d[r]['status'],'O')
  self.assertIn('transferred them to the cities',d['Gen.47.21']['after'])
  self.assertIn('head of the bed',d['Gen.47.31']['after'])
  self.assertIn('Shiloh',d['Gen.49.10']['after'])
  self.assertIn('in the place of God',d['Gen.50.19']['after'])
 def test_coverage_audit(self):
  import genesis_coverage_055 as c
  d=c.generate()
  self.assertEqual(c.read(c.OUT),d)
  self.assertEqual(len(d['chapters']),50)
  self.assertEqual(d['draft_verses'],1533)
  self.assertEqual(d['distinct_verse_decisions'],1378)
  self.assertEqual(d['verses_without_explicit_overlay_decision'],155)
  self.assertEqual(d['overlay_decision_rows'],1707)
  self.assertEqual(d['distinct_verses_with_any_open_decision'],368)
  self.assertTrue(all(not x['no_explicit_overlay_decision'] for x in d['chapters'][15:]))
