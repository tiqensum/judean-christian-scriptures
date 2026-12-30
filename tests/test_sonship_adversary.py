import sys,unittest,collections,re,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,sonship_adversary as sa,creation_agency as ca
class SonshipAdversaryTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=sa.generate();cls.reg,cls.w,cls.h,cls.g=sa.read_sources();cls.dec={x['reference']:x for x in cls.d['decisions']}
 def test_reproducibility(self):
  self.assertEqual(self.d,jcs.read(sa.OUT));self.assertEqual(sa.render(self.d),(jcs.ROOT/sa.PREVIEW).read_text())
 def test_complete_scan_receipts(self):
  self.assertEqual(len(self.reg['hebrew']['scanned_books']),39);self.assertEqual(self.reg['hebrew']['scanned_verse_elements'],23213);self.assertEqual(self.reg['greek']['scanned'],7943)
  self.assertEqual(len(self.w),1737);self.assertEqual(self.d['metrics']['diagnostic_witnesses'],1173);self.assertEqual(self.d['metrics']['exact_prior_overlap'],236)
 def test_hebrew_construction_not_identity(self):
  inv=self.d['source_inventory'];pairs=inv['adjacent_son_divine_pairs'];exact={x['reference'] for x in pairs if x['lane']=='exact_definite_benei_ha_elohim'}
  self.assertEqual(exact,{'Gen.6.2','Gen.6.4','Job.1.6','Job.2.1'});self.assertEqual({x['reference'] for x in pairs if x['lane']=='benei_elohim_without_article'},{'Job.38.7'})
  self.assertEqual({x['reference'] for x in pairs if x['lane']=='not_construct_pair_suffix_or_predicate'},{'Deut.8.5','Judg.17.2'})
  self.assertIn('בְּנֵ֥י אֵֽל חָֽי',self.w['Hos.2.1']['text'])
  self.assertIn('ἀγγέλου θεοῦ',self.w['Swete:55-dan.tsv.3.92']['text'])
 def test_nephilim_edition_and_context(self):
  x=self.d['source_inventory']['hebrew']['5303'];self.assertEqual(collections.Counter(q['reference'] for q in x),{'Gen.6.4':1,'Num.13.33':2})
  self.assertIn('αγγελοι',sa.normalized(self.w['Swete:01-gen.tsv.6.2']['text']))
  self.assertIn('υιοι του θεου',sa.normalized(self.w['Swete:01-gen.tsv.6.4']['text']))
  self.assertIn('γιγαντασ',sa.normalized(self.w['Swete:04-num.tsv.13.33']['text']));self.assertNotIn('ενακ',sa.normalized(self.w['Swete:04-num.tsv.13.33']['text']))
  self.assertIn('went in to',self.dec['Gen.6.4']['after']);self.assertEqual('bounded_open',self.dec['Gen.6.4']['wording'])
 def test_adversary_roles(self):
  h=self.d['source_inventory']['hebrew'];self.assertEqual(len(h['7854']),27);self.assertEqual(len(h['7853']),6);self.assertFalse(any(x['reference'].startswith('Gen.') for x in h['7854']+h['7853']))
  self.assertEqual(sum(x['definite_article'] for x in h['7854']),17)
  self.assertIn('YHWH messenger',{x['role'].split(',')[0] for x in h['7854'] if x['reference']=='Num.22.22'})
  self.assertIn('διάβολος',self.w['Swete:13-1chr.tsv.21.1']['text'])
  self.assertIn('Σατανᾶ',self.g['01.16.23']);self.assertIn('διάβολός',self.g['04.06.70'])
  self.assertEqual(self.d['source_inventory']['greek_counts'],{'satan':36,'devil':37,'angel':176,'archangel':2,'equal_to_angels':1})
 def test_jude_peter_korah(self):
  self.assertIn('ἀγγέλων ἁμαρτησάντων',self.g['22.02.04']);self.assertIn('σειροῖς ζόφου',self.g['22.02.04']);self.assertIn('ταρταρώσας',self.g['22.02.04'])
  self.assertIn('τὴν ἑαυτῶν ἀρχὴν',self.g['26.01.06']);self.assertIn('τὸ ἴδιον οἰκητήριον',self.g['26.01.06']);self.assertIn('τούτοις',self.g['26.01.07']);self.assertIn('Κόρε',self.g['26.01.11'])
  self.assertIn('λειτουργεῖν τὰς λειτουργίας',self.w['Swete:04-num.tsv.16.9']['text']);self.assertNotIn('αγγελ',sa.normalized(self.w['Swete:04-num.tsv.16.9']['text']))
  self.assertIn('ᾅδου',self.w['Swete:04-num.tsv.16.33']['text']);self.assertNotIn('ταρταρ',sa.normalized(self.w['Swete:04-num.tsv.16.33']['text']))
  self.assertIn('ἐν ἡμέραις Νῶε',self.g['21.03.20']);self.assertIn('πνεύμασιν',self.g['21.03.19'])
 def test_modal_distinctions(self):
  self.assertIn('ἀποθανεῖν ἔτι δύνανται',self.g['03.20.36']);self.assertIn('ἰσάγγελοι',self.g['03.20.36']);self.assertIn('οὐ δύναται ἁμαρτάνειν',self.g['23.03.09'])
  self.assertIn('μόνος ἔχων ἀθανασίαν',self.g['15.06.16']);self.assertIn('πάντες',self.g['19.01.14'])
  f=self.d['conditional_models'];self.assertEqual(f['tested_states'],72)
  self.assertTrue(any(x['sin'] and x['deathless'] for x in f['mortality']))
  self.assertFalse(any(x['sin'] and x['deathless'] and x['sin_necessarily_death'] for x in f['mortality']))
  self.assertTrue(any(x['now_obeys'] and x['past_sin'] for x in f['history']))
  self.assertEqual(len(f['resurrection_comparison']),4);self.assertTrue(any(not x['same_species'] and not x['equal_impeccability'] for x in f['resurrection_comparison']))
  self.assertFalse(any(all(x.values()) for x in f['nonmarriage_scope']))
  self.assertTrue(any(x['external_temptation'] for x in f['accountability']))
 def test_overlay_and_release_block(self):
  prior=jcs.read(ca.OUT);changes={r for r,h in self.d['candidate_hashes'].items() if h!=prior['candidate_hashes'][r]};self.assertEqual(changes,{'Gen.6.4','Gen.6.5'})
  self.assertEqual(len(self.d['candidate_hashes']),1533);self.assertEqual(self.d['metrics']['reviewed_genesis_verses'],23)
  self.assertIn('every inclination',self.dec['Gen.6.5']['after']);self.assertIn('sons of God',self.dec['Gen.6.2']['after']);self.assertEqual(self.dec['Gen.6.2']['wording'],'bounded_open')
  self.assertEqual(self.d['release'],'BLOCKED');self.assertEqual(self.d['human_approved'],0);self.assertEqual(self.d['metrics']['release_blocked'],1533)
if __name__=='__main__':unittest.main()
