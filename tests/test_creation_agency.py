import collections,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import creation_agency as ca,jcs,translation_closure as tc
class CreationAgencyTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=ca.gen();cls.w=cls.d['witnesses'];cls.dec={x['reference']:x for x in cls.d['decisions']};cls.groups={x['id']:x for x in cls.d['groups']}
 def test_reproducible(self):
  self.assertEqual(self.d,jcs.read(ca.OUT));self.assertEqual(ca.render(self.d),(jcs.ROOT/ca.PREVIEW).read_text())
 def test_source_witnesses(self):
  m=self.d['metrics'];self.assertEqual(m['selected_external_witnesses'],850);self.assertEqual(m['selected_context_not_group_used'],0);self.assertGreater(m['previous_source_exact_overlaps'],200)
  for r,w in self.w.items():self.assertEqual(w['text_sha256'],jcs.digest(w['text']))
  for g in self.groups.values():self.assertTrue(g['references']);self.assertTrue(set(g['references'])<=set(self.w))
 def test_complete_genesis_lexeme_inventory(self):
  c=jcs.corpus()
  for lemma,n in [('7307',11),('4397',17)]:
   expected={r:tuple(w['id'] for w in q['tokens'] if w['lemma'].split('/')[-1].split()[0]==lemma) for r,q in c.items()}
   expected={r:ids for r,ids in expected.items() if ids}
   observed={x['reference']:tuple(x['token_ids']) for x in self.d['full_genesis_lexeme_roles'][lemma]}
   self.assertEqual(observed,expected);self.assertEqual(len(observed),n)
  roles={x['reference']:x['role'] for x in self.d['full_genesis_lexeme_roles']['4397']}
  self.assertIn('human',roles['Gen.32.4']);self.assertIn('divine',roles['Gen.32.2'])
 def test_three_kinds_of_agency_evidence(self):
  self.assertIn('מַלְאַ',self.w['Gen.22.11']['text']);self.assertIn('מִמֶּ',self.w['Gen.22.12']['text'])
  self.assertIn('כִּ֥י שְׁמִ֖י בְּקִרְבּֽוֹ',self.w['Exod.23.21']['text'])
  self.assertIn('מַלְאָךְ',self.w['Hos.12.5']['text']);self.assertIn('לְבַדִּ֔י',self.w['Isa.44.24']['text'])
  self.assertIn('δι’ οὗ τὰ πάντα',self.w['07.08.06']['text']);self.assertIn('δι’ αὐτοῦ',self.w['12.01.16']['text'])
 def test_edition_boundaries(self):
  self.assertIn('ὡς θεοί',self.w['Swete:01-gen.tsv.3.5']['text'])
  self.assertIn('ἀγγέλων θεοῦ',self.w['Swete:05-deut.tsv.32.8']['text'])
  self.assertIn('Ἰσρα',self.w['Swete:01-gen.tsv.32.28']['text'])
  self.assertIn('ἔκτισέν με',self.w['Swete:27-prov.tsv.8.22']['text'])
  self.assertIn('לָנוּ',self.w['Isa.6.8']['text'].replace('֑','').replace('֣','').replace('֔','').replace('֖','').replace('֗','').replace('֙','').replace('ֽ',''))
  self.assertIn('πρὸς τὸν λαὸν τοῦτον',self.w['Swete:47-isa.tsv.6.8']['text'])
 def test_overlay_preservation(self):
  prior=jcs.read(tc.P);self.assertEqual(len(self.d['candidate_hashes']),1533);self.assertEqual(set(self.d['candidate_hashes']),set(prior['candidate_hashes']))
  changes={r for r,h in prior['candidate_hashes'].items() if h!=self.d['candidate_hashes'][r]};self.assertEqual(changes,{'Gen.3.5','Gen.35.7'})
  for r,d in self.dec.items():self.assertEqual(d['base_sha256'],prior['candidate_hashes'][r]);self.assertEqual(d['candidate_sha256'],self.d['candidate_hashes'][r]);self.assertTrue(d['retained_alternative'] and d['reopen'])
  self.assertIn('spirit of God',self.dec['Gen.1.2']['after']);self.assertIn('divine beings',self.dec['Gen.3.5']['after'])
  self.assertEqual(self.dec['Gen.6.2']['agency_wording'],'bounded_open');self.assertEqual(self.dec['Gen.35.7']['agency_wording'],'bounded_open')
  self.assertIn('from YHWH',self.dec['Gen.19.24']['after']);self.assertIn('let us',self.dec['Gen.1.26']['after'].lower())
 def test_model_boundaries(self):
  d=self.d['conditional_models'];self.assertEqual(d['tested_states'],72)
  self.assertEqual(len(d['role_attribution']),4);self.assertEqual(len(d['with_irreflexive_personal_sending']),2)
  self.assertEqual({x['shared_nature'] for x in d['with_irreflexive_personal_sending']},{False,True})
  self.assertTrue(any(x['one_ultimate_source'] and x['mediated_participant'] for x in d['creation']))
  self.assertFalse(any(x['one_ultimate_source'] and x['rival_independent_source'] for x in d['creation']))
  self.assertTrue(any(x['prospective_ascription'] and not x['prior_personal_existence'] for x in d['prior_possession']))
  self.assertTrue(all(not x['actual_prior_personal_possession'] or x['prior_personal_existence'] for x in d['prior_possession']))
  self.assertFalse(any(x['bare_inert_only'] and not x['attributed_action'] for x in d['spirit_predicates']))
 def test_release(self):
  self.assertEqual(self.d['release'],'BLOCKED');self.assertEqual(self.d['human_approved'],0);self.assertEqual(self.d['metrics']['release_blocked'],1533)
if __name__=='__main__':unittest.main()
