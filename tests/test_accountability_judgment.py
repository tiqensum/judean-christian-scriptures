import unittest,sys,re,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,accountability_judgment as aj
class TestAccountabilityJudgment(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=aj.generate()
 def test_reproducible_source_groups(self):
  self.assertEqual(self.d,jcs.read('evidence/accountability-judgment.json'))
  self.assertEqual(self.d['source_selection'],{'greek_rows':181,'same_edition_overlap_exact':91,'new_relative_to_prior_source_loader':90})
  self.assertEqual(self.d['metrics'],{'groups':10,'distinct_references':187,'witness_uses':267,'diagnostic_phrases':47})
  for g in self.d['groups']:
   self.assertTrue(g['adverse_and_alternative'] and g['reopening_test'])
   self.assertEqual(g['status'],'BOUNDED_OPEN')
 def test_scope_minimal_conflict(self):
  s=self.d['conditional_models']['scope']
  self.assertEqual(s['evaluations'],64);self.assertEqual(s['inconsistent_sets'],1)
  for row in s['rows']:
   b=row['bridges']; got=row['viable_states']
   expected=[]
   for t,r,a in itertools.product((False,True),repeat=3):
    if t and not r:continue
    if b['all_dead_in_tomb_domain'] and not t:continue
    if b['raising_requires_accountability'] and r and not a:continue
    if b['accountability_requires_explicit_revelation'] and a:continue
    expected.append({'in_tomb_domain':t,'raised':r,'accountable':a})
   self.assertEqual(got,expected)
   self.assertEqual(row['conflict'],all(b.values()))
 def test_timing_constraints(self):
  t=self.d['conditional_models']['time']
  self.assertEqual((t['evaluations'],t['inconsistent_sets']),(216,1))
  for row in t['rows']:
   self.assertEqual(row['conflict'],all(row['constraints'].values()))
   self.assertEqual(row['viable']==0,row['conflict'])
  p=t['phased_countermodel'];self.assertLess(p['emergence'],p['verdict']);self.assertLess(p['verdict'],p['grant']);self.assertLessEqual(p['grant'],p['completed_raising'])
 def test_krisis_and_knowledge_controls(self):
  d=self.d['conditional_models'];h=d['hearing']['states']
  self.assertEqual(sum(x['tribunal'] and x['no_adverse'] for x in h),1)
  self.assertEqual(sum(x['tribunal'] and x['no_appearance'] for x in h),0)
  cases={(x['knows'],x['wrong']):x['penalty_rank'] for x in d['knowledge_control']['cases']}
  self.assertGreater(cases[False,True],0);self.assertGreater(cases[True,True],cases[False,True])
  self.assertEqual(cases[True,False],0)
 def test_paired_names(self):
  l=re.findall(r'^theorem (\w+)',Path('formal/AccountabilityJudgment.lean').read_text(),re.M)
  i=re.findall(r'^lemma (\w+)',Path('formal/Accountability_Judgment.thy').read_text(),re.M)
  p=jcs.read('formal/accountability-judgment-correspondence.json')['pairs']
  self.assertEqual(l,i);self.assertEqual(l,[x['lean'].split('.')[-1] for x in p])
  self.assertEqual(i,[x['isabelle'].split('.')[-1] for x in p]);self.assertEqual(len(p),18)
 def test_drafts_not_approved(self):
  self.assertEqual(self.d['translation_release'],'BLOCKED')
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
