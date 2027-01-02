import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_peor_census_succession as m
class NumbersPeorCensusSuccession(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']};cls.metrics=cls.d['metrics']
 def test_ledger(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-peor-census-succession.json').read_text())
 def test_draft(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-25-27-candidate.md').read_text())
 def test_registry(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_pairs(self):self.assertEqual([self.metrics[x] for x in ('draft_verses','hebrew_rows','greek_rows','paired_rows')],[107,107,106,107])
 def test_chapters(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (25,26,27)],[19,65,23])
 def test_shared_row(self):
  a,b=[self.rows[x]['swete'] for x in ('Num.25.19','Num.26.1')]
  self.assertEqual(a,b);self.assertEqual(a['displayed_reference'],'26.1')
 def test_native_labels(self):self.assertEqual(set(m.MAP.values()),set(m.GREEK_EXPECTED));self.assertEqual(len(set(m.MAP.values())),106)
 def test_reordering(self):
  for x,y in [('26.15','26.24'),('26.19','26.15'),('26.23','26.19'),('26.26','26.22'),('26.28','26.32'),('26.38','26.42'),('26.44','26.28')]:self.assertEqual(m.MAP[x],y)
 def test_open(self):self.assertEqual(self.metrics['bounded_open'],31)
 def test_peor_count(self):self.assertEqual(self.a['peor']['plague_total'],24000)
 def test_reception_count(self):self.assertEqual(self.a['reception_count']['stated_count'],23000);self.assertIn('One day',self.a['reception_count']['scope'])
 def test_peace_token(self):self.assertEqual(self.a['peor']['peace']['tokens'][0]['id'],'04z9v')
 def test_atonement_token(self):self.assertEqual(self.a['peor']['atonement']['tokens'][0]['id'],'04Nnj')
 def test_covenants(self):
  self.assertIn('covenant of peace',self.rows['Num.25.12']['candidate']);self.assertIn('priesthood',self.rows['Num.25.13']['candidate'])
 def test_hebrew_total(self):self.assertEqual(self.a['census']['hebrew_sum'],601730)
 def test_greek_total(self):self.assertEqual(self.a['census']['swete_sum'],570930)
 def test_stated_total(self):self.assertEqual(self.a['census']['stated_total_both'],601730)
 def test_shortfall(self):self.assertEqual(self.a['census']['swete_shortfall'],30800)
 def test_tribes(self):self.assertEqual(len(set(x['tribe'] for x in self.a['census']['components'])),12)
 def test_differences(self):self.assertEqual({x['tribe'] for x in self.a['census']['components'] if x['hebrew']!=x['swete']},{'Gad','Benjamin','Dan','Asher','Naphtali'})
 def test_dan_chi(self):self.assertIn('χ᾽',self.rows['Num.26.43']['swete']['text'])
 def test_asher_chi(self):self.assertIn('χ᾽',self.rows['Num.26.47']['swete']['text'])
 def test_census_delta(self):self.assertEqual(self.a['census']['hebrew_delta'],-1820)
 def test_levites(self):self.assertEqual([self.a['census'][x] for x in ('levites_first','levites_second')],[22000,23000]);self.assertIn('one month',self.rows['Num.26.62']['candidate'])
 def test_allocation(self):self.assertTrue(self.a['allocation']['number'] and self.a['allocation']['lot'])
 def test_korah(self):self.assertTrue(self.a['korah']['sons_explicitly_did_not_die'])
 def test_exceptions(self):self.assertEqual(self.a['census']['named_exceptions'],['Caleb','Joshua'])
 def test_daughters(self):self.assertEqual(self.a['inheritance']['daughters'],['Mahlah','Noah','Hoglah','Milcah','Tirzah'])
 def test_fallback(self):self.assertEqual(self.a['inheritance']['fallback_no_son'],['daughter','brothers','fathers_brothers','nearest_kin'])
 def test_inheritance_map(self):
  x=next(x for x in self.d['formal_mapping'] if x['theorem']=='daughter_priority')
  self.assertTrue({'Num.27.7','Num.27.8','Num.27.9','Num.27.10','Num.27.11'}.issubset(x['source_references']))
 def test_ruach_tokens(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['ruach']['current']],['04yBS','04AQt'])
 def test_ruach_bridge(self):self.assertEqual(self.a['ruach']['prior']['reference'],'Num.16.22')
 def test_inquiry_open(self):self.assertEqual(self.rows['Num.27.21']['status'],'O')
 def test_controls(self):self.assertEqual(self.metrics['source_controls'],90)
 def test_formal(self):self.assertEqual(self.metrics['formal_theorems'],48)
 def test_nt(self):self.assertEqual(self.metrics['nt_reception_verses'],15);self.assertTrue({'1Cor.10.8','Rev.2.14','Heb.4.8','Matt.9.36'}.issubset(self.d['reception_witnesses']))
 def test_variant(self):self.assertEqual(self.metrics['native_variant_notes'],1)
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
