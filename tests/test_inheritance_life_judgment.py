import unittest,sys,hashlib,json,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,inheritance_life_judgment as ilj
class TestInheritanceLifeJudgment(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=ilj.generate()
 def test_exact_evidence(self):
  self.assertEqual(self.d,jcs.read('evidence/inheritance-life-judgment.json'))
  self.assertEqual(self.d['metrics'],{'groups':12,'distinct_references':154,'witness_uses':201,'diagnostic_phrases':44})
  for g in self.d['groups']:
   self.assertTrue(g['direct_observation'])
   self.assertTrue(g['adverse_evidence_and_alternative'])
   self.assertTrue(g['reopening_test'])
   for w in g['witnesses']:
    self.assertEqual(ilj.sha(w['source_path']),w['source_sha256'])
 def test_every_bridge_set_and_countermodel(self):
  f=self.d['dependency_test']
  self.assertEqual((f['bridge_sets'],f['trial_states'],f['evaluation_count'],f['forcing_sets']),(16,32,512,1))
  self.assertTrue(f['all_consistent'])
  def accepts(b,t):
   return ((not b['personal_due'] or not b['future_fulfillment'] or t['personal_receipt'])
    and (not b['embodied_receipt'] or not t['personal_receipt'] or t['bodily_alive_at_receipt'])
    and (not b['revival_for_life'] or not t['bodily_alive_at_receipt'] or t['raised_after_death']))
  for row in f['rows']:
   self.assertEqual(row['forces_raising'],all(row['bridges'].values()))
   if row['forces_raising']:
    self.assertIsNone(row['no_raising_countermodel'])
    self.assertEqual(row['viable'],4)
   else:
    t=row['no_raising_countermodel'];self.assertTrue(accepts(row['bridges'],t));self.assertFalse(t['raised_after_death'])
  for model in f['full_bridge_countermodels'].values():
   self.assertTrue(accepts(f['rows'][-1]['bridges'],model))
 def test_all_source_premises_are_scoped(self):
  self.assertEqual(self.d['translation_release'],'BLOCKED')
  self.assertEqual(self.d['base_reconciliation_sha256'],ilj.sha('evidence/genesis-reconciliation.json'))
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
  cases={g['id']:g for g in self.d['groups']}
  self.assertIn('many sleepers',cases['judgment_scope']['direct_observation'])
  self.assertIn('raised incorruptible',cases['raising_judgment_transformation_order']['adverse_evidence_and_alternative'])
  self.assertIn('no rest',cases['final_judgment_duration_and_subject']['direct_observation'])
 def test_today_grammar_controls_not_closure(self):
  q=self.d['today_attachment']
  self.assertEqual(len(q['gospel_rows']),2)
  self.assertEqual(len(q['deuteronomy_rows']),4)
  self.assertIn('provisionally',q['preference'])
  self.assertIn('alternate',q['preference'])
 def test_exact_formal_pairs(self):
  a=jcs.read('formal/inheritance-life-judgment-correspondence.json')['pairs']
  L=re.findall(r'^theorem (\w+)',Path('formal/InheritanceLifeJudgment.lean').read_text(),re.M)
  I=re.findall(r'^lemma (\w+)',Path('formal/Inheritance_Life_Judgment.thy').read_text(),re.M)
  self.assertEqual(L,I)
  self.assertEqual(L,[p['lean'].split('.')[-1] for p in a])
  self.assertEqual(I,[p['isabelle'].split('.')[-1] for p in a])
  self.assertEqual(len(a),21)
