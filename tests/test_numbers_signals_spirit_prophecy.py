import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_signals_spirit_prophecy as m
class NumbersSignalsSpiritProphecy(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']}
 def test_ledger_replay(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-signals-spirit-prophecy.json').read_text())
 def test_draft_replay(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-10-12-candidate.md').read_text())
 def test_registry_replay(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_all_rows(self):self.assertEqual(len(self.rows),87)
 def test_chapter_counts(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (10,11,12)],[36,35,16])
 def test_pair_count(self):self.assertEqual(self.d['metrics']['paired_rows'],87)
 def test_open_count(self):self.assertEqual(self.d['metrics']['bounded_open'],31)
 def test_trumpet_count(self):self.assertEqual(self.a['trumpets'],2)
 def test_alarm_scope(self):self.assertEqual((self.a['hebrew_named_alarms'],self.a['swete_named_alarms']),(2,4))
 def test_third_fourth_not_hebrew(self):
  h=m.norm(self.rows['Num.10.6']['hebrew']['text']);self.assertNotIn('שליש',h);self.assertNotIn('רביע',h)
 def test_third_fourth_swete(self):
  g=m.norm(self.rows['Num.10.6']['swete']['text'])
  for a in ['σημασιαν τριτην','σημασιαν τεταρτην']:self.assertIn(m.norm(a),g)
 def test_assembly_not_alarm(self):self.assertIn('not sound an alarm',self.rows['Num.10.7']['candidate'])
 def test_camp_roles(self):self.assertIn('Gershon',self.rows['Num.10.17']['candidate']);self.assertIn('Kohathites',self.rows['Num.10.21']['candidate'])
 def test_prior_camp(self):
  x=next(x for x in self.d['formal_mapping'] if x['theorem']=='march_camp_order_preserved')
  self.assertEqual(len(x['prior_evidence']['witnesses']),5)
 def test_hobab_open(self):self.assertEqual(self.rows['Num.10.31']['status'],'O')
 def test_elders_count_models(self):
  for r in self.a['count_readings']:self.assertEqual(r['tent']+r['camp'],r['registered'])
 def test_count_unresolved(self):self.assertIn('UNRESOLVED',self.a['count_status'])
 def test_camp_prophecy(self):
  r=self.rows['Num.11.26']['candidate'];self.assertIn('registered',r);self.assertIn('not gone out',r);self.assertIn('prophesied in the camp',r)
 def test_ruach_lemma(self):self.assertEqual(self.a['lexical']['lemma'],'7307')
 def test_ruach_genesis_prior(self):self.assertEqual(len(self.a['lexical']['genesis_hits']),11)
 def test_ruach_genesis_links(self):self.assertEqual([x['reference'] for x in self.a['lexical']['genesis_linked_decisions']],['Gen.1.2','Gen.8.1','Gen.41.38'])
 def test_ruach_number_occurrences(self):self.assertEqual(sum(len(x['hebrew_tokens']) for x in self.a['lexical']['numbers_attestations']),6)
 def test_ruach_number_roles(self):self.assertEqual(len(self.a['lexical']['numbers_attestations']),5)
 def test_ruach_same_lemma(self):
  for x in self.a['lexical']['numbers_attestations']:
   for t in x['hebrew_tokens']:self.assertIn('7307',t['lemma'].split('/'))
 def test_duration_open(self):self.assertEqual(self.rows['Num.11.25']['status'],'O')
 def test_wish_not_assertion(self):self.assertIn('Who would grant',self.rows['Num.11.29']['candidate'])
 def test_form_glory(self):
  r=self.rows['Num.12.8'];self.assertIn(m.norm('תמנת יהוה'),m.norm(r['hebrew']['text']));self.assertIn(m.norm('δοξαν Κυριου'),m.norm(r['swete']['text']))
 def test_miriam_wait(self):self.assertEqual(self.a['miriam_outside_days'],7);self.assertIn('until Miriam was received back',self.rows['Num.12.15']['candidate'])
 def test_controls(self):self.assertEqual(self.d['metrics']['source_controls'],81)
 def test_formal(self):self.assertEqual(self.d['metrics']['formal_theorems'],48)
 def test_nt(self):self.assertEqual(self.d['metrics']['nt_reception_verses'],17)
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
