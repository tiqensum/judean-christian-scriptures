import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import numbers_accountability_inheritance_journey as m
class NumbersAccountabilityInheritanceJourney(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=m.generate();cls.a=cls.d['constraints'];cls.rows={r['reference']:r for r in cls.d['decisions']};cls.metrics=cls.d['metrics'];cls.i=cls.a['inventory'];cls.j=cls.a['journey'];cls.g=cls.a['grant']
 def test_ledger(self):self.assertEqual(m.dump(self.d),(ROOT/'evidence/numbers-accountability-inheritance-journey.json').read_text())
 def test_draft(self):self.assertEqual(m.render(self.d),(ROOT/'translation/numbers-31-33-candidate.md').read_text())
 def test_registry(self):self.assertEqual(m.dump(m.registry()),(m.S/'registry.json').read_text())
 def test_pairs(self):self.assertEqual([self.metrics[x] for x in ('draft_verses','hebrew_rows','greek_rows','paired_rows')],[152,152,152,152])
 def test_chapters(self):self.assertEqual([sum(r.startswith(f'Num.{c}.') for r in self.rows) for c in (31,32,33)],[54,42,56])
 def test_alignment(self):self.assertEqual(m.MAP,{x:x for x in m.EXPECTED})
 def test_open(self):self.assertEqual(self.metrics['bounded_open'],59)
 def test_balaam(self):
  self.assertEqual(self.a['balaam']['current']['tokens'][0]['id'],'04A64');self.assertFalse(self.a['balaam']['prior_25_names_balaam']);self.assertTrue(self.a['balaam']['current_31_names_balaam'])
 def test_peor(self):self.assertEqual(self.a['balaam']['peor']['tokens'][0]['id'],'04TAs')
 def test_trespass(self):self.assertEqual(self.a['balaam']['trespass']['tokens'][0]['id'],'04Kxy')
 def test_purification(self):
  p=self.a['purification'];self.assertEqual([p['outside_days'],p['wash_day']],[7,7]);self.assertEqual(p['purification_days'],[3,7])
 def test_entry(self):self.assertIn('afterward you shall enter',self.rows['Num.31.24']['candidate'])
 def test_niddah(self):self.assertEqual(self.a['purification']['niddah']['tokens'][0]['id'],'04iVf');self.assertEqual(self.a['purification']['prior_niddah']['reference'],'Num.19.9')
 def test_nephesh_contact(self):self.assertEqual(self.a['purification']['nephesh_contact']['tokens'][0]['id'],'04XJg')
 def test_total(self):self.assertEqual(self.i['total'],[675000,72000,61000,32000])
 def test_hebrew_half(self):self.assertEqual(self.i['hebrew_half'],[337500,36000,30500,16000])
 def test_swete_half(self):self.assertEqual(self.i['swete_half'],[335500,36000,30500,16000])
 def test_swete_shortfall(self):self.assertEqual(self.i['swete_sheep_partition_shortfall'],2000)
 def test_priest_rate(self):self.assertEqual(self.i['priest_rate'],500)
 def test_levite_rate(self):self.assertEqual(self.i['levite_rate'],50)
 def test_levy_report_vs_projection(self):self.assertEqual(self.i['reported_priest_share'],[675,72,61,32]);self.assertEqual(self.i['swete_priest_projection'],[671,72,61,32]);self.assertEqual(self.i['swete_sheep_levy_difference'],4)
 def test_derived_levite_share(self):self.assertEqual(self.i['derived_levite_share'],[6750,720,610,320]);self.assertIn('not independently enumerated',self.i['scope'])
 def test_nephesh_count(self):self.assertEqual([x['tokens'][0]['id'] for x in self.a['nephesh']['human_count'][:3]],['04qEw','04bgi','044Xq'])
 def test_atonement(self):self.assertEqual(self.a['nephesh']['kipper']['tokens'][0]['id'],'04SpP');self.assertEqual(self.a['nephesh']['atonement']['tokens'][0]['id'],'04ZQj');self.assertEqual(self.a['nephesh']['prior_peor_kipper']['tokens'][0]['id'],'04Nnj')
 def test_gold(self):self.assertEqual(self.i['gold_shekels'],16750)
 def test_donkey_numeral(self):self.assertIn('φ᾽',self.rows['Num.31.39']['swete']['text'])
 def test_grant(self):self.assertTrue(self.g['gilead_if_both']);self.assertTrue(self.g['canaan_if_no_cross']);self.assertEqual(self.g['crossed_without_completion'],'UNSPECIFIED')
 def test_conditional_sources(self):
  x=next(x for x in self.d['formal_mapping'] if x['theorem']=='grant_requires_both')
  self.assertTrue({'Num.32.29','Num.32.30'}.issubset(x['source_references']))
 def test_recipients(self):self.assertEqual(self.g['recipient_groups'],['Gad','Reuben','half Manasseh'])
 def test_speech(self):self.assertEqual(self.g['speech']['tokens'][0]['id'],'04SuB');self.assertEqual(self.g['prior_speech']['tokens'][0]['id'],'0446D')
 def test_discourage(self):self.assertEqual([x['tokens'][0]['id'] for x in self.g['discourage']],['04wbr','04RKR']);self.assertEqual(self.g['prior_vow_restraint']['tokens'][0]['id'],'04exb')
 def test_qere(self):
  v=self.rows['Num.32.7']['hebrew']['variant_notes'];self.assertTrue(any(x['attributes'].get('type')=='variant' for x in v))
 def test_explicit_return(self):self.assertIn('until the sons of Israel inherit',self.rows['Num.32.18']['candidate'])
 def test_journey_rows(self):self.assertEqual(len(self.j['entries']),41)
 def test_journey_counts(self):self.assertEqual([self.j[k] for k in ('hebrew_edges','swete_edges','hebrew_positions','swete_positions')],[41,42,42,43])
 def test_extra_greek(self):self.assertEqual(self.j['extra_greek_transition'],'33.36');self.assertEqual([e['reference'] for e in self.j['entries'] if e['swete_edges']==2],['Num.33.36'])
 def test_not_unique_places(self):self.assertIn('not unique locations',self.j['scope'])
 def test_departure(self):self.assertEqual(self.j['departure_date'],[1,15])
 def test_aaron(self):self.assertEqual(self.j['aaron_date'],[40,5,1]);self.assertEqual(self.j['aaron_age'],123)
 def test_record_token(self):self.assertEqual([t['id'] for t in self.j['record']['tokens']],['04p1D','04bpY'])
 def test_allocation(self):self.assertEqual([t['id'] for t in self.a['allocation']['lot']['tokens']],['04Lv9','04KZZ']);self.assertTrue(self.a['allocation']['relative_size_named'])
 def test_prior_links(self):self.assertEqual(len(self.a['prior_witnesses']),10)
 def test_controls(self):self.assertEqual(self.metrics['source_controls'],119)
 def test_formal(self):self.assertEqual(self.metrics['formal_theorems'],46)
 def test_nt(self):self.assertEqual(self.metrics['nt_reception_verses'],28);self.assertTrue({'Rev.2.14','Heb.9.13','Heb.3.17','Jas.5.12','1Cor.10.11'}.issubset(self.d['reception_witnesses']))
 def test_variant(self):self.assertEqual(self.metrics['native_variant_notes'],1)
 def test_release(self):self.assertEqual(self.d['release'],'BLOCKED');self.assertTrue(all(r['release']=='BLOCKED' for r in self.rows.values()))
