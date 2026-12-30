import itertools,re,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,atonement_reconciliation as ar
class TestAtonementReconciliation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=ar.generate()
 def test_source_evidence_and_count(self):
  self.assertEqual(self.d,jcs.read('evidence/atonement-reconciliation.json'))
  self.assertEqual(self.d['metrics'],{'groups':13,'distinct_references':406,'witness_uses':497,'unique_diagnostic_phrases':71})
  self.assertEqual(self.d['source_selection'],{'hebrew_rows':121,'greek_rows':203,'swete_rows':24,'exact_overlaps':45,'greek_exact_overlaps':40,'new_greek_relative_to_prior_source_loaders':163})
  for g in self.d['groups']:
   self.assertEqual(g['status'],'BOUNDED_OPEN');self.assertTrue(g['adverse_and_alternative'] and g['reopening_test'])
 def test_local_vs_economy(self):
  m=self.d['conditional_models']['ritual'];self.assertEqual(m['trial_states'],16)
  self.assertEqual(m['local_rule_viable'],[])
  self.assertEqual({x['final_removal'] for x in m['economy_rule_viable']},{True,False})
  for t in m['economy_rule_viable']:self.assertTrue(t['forgiven'] and t['economy_blood'] and not t['local_bloodshed'])
 def test_bearing_not_personal_guilt(self):
  m=self.d['conditional_models']['bearing'];self.assertEqual(m['identity_viable'],[])
  self.assertEqual(len(m['anchor_viable']),4)
  self.assertEqual({(t['adverse_burden'],t['legal_liability']) for t in m['anchor_viable']},set(itertools.product((False,True),repeat=2)))
  for t in m['anchor_viable']:self.assertTrue(t['bears_others_sins']);self.assertFalse(t['personal_guilt'])
 def test_resurrection_counterfactual(self):
  m=self.d['conditional_models']['life'];self.assertEqual(m['paul_viable'],[{'death':True,'risen':False,'still_in_sins':True}]);self.assertEqual(m['death_alone_viable'],[])
 def test_application_dependency(self):
  m=self.d['conditional_models']['application'];self.assertEqual((m['evaluations'],m['forcing_sets']),(64,1))
  self.assertTrue(m['all_consistent'])
  for r in m['rows']:
   b=r['bridges'];vs=[]
   for rec,cont,done in itertools.product((False,True),repeat=3):
    if b['receipt'] and not rec:continue
    if b['continuance'] and not cont:continue
    if b['completion_promise'] and rec and cont and not done:continue
    vs.append({'reconciled':rec,'continued':cont,'completed':done})
   self.assertEqual(r['viable_states'],vs);self.assertEqual(r['forces_completion'],all(b.values()))
 def test_formation_and_pairs(self):
  m=self.d['conditional_models']['formation'];self.assertEqual({r['bodily_incorruptible'] for r in m['viable']},{False,True})
  l=re.findall(r'^theorem (\w+)',Path('formal/AtonementReconciliation.lean').read_text(),re.M)
  i=re.findall(r'^lemma (\w+)',Path('formal/Atonement_Reconciliation.thy').read_text(),re.M)
  p=jcs.read('formal/atonement-reconciliation-correspondence.json')['pairs']
  self.assertEqual(l,i);self.assertEqual(l,[r['lean'].split('.')[-1] for r in p]);self.assertEqual(i,[r['isabelle'].split('.')[-1] for r in p]);self.assertEqual(len(p),26)
 def test_release_blocked(self):
  self.assertEqual(self.d['translation_release'],'BLOCKED')
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
