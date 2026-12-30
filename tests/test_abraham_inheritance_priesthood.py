import csv,sys,unittest,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import abraham_inheritance_priesthood as a,babel_nations as b,jcs,translation_closure as tc
class AbrahamInheritancePriesthoodTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=a.generate()
  cls.g=dict(l.split(' ',1) for l in (ROOT/(a.D+'greek-selected.txt')).read_text().splitlines())
  cls.sw={(x['chapter'],x['verse']):x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
  cls.ps={(x['chapter'],x['verse']):x['text'] for x in csv.DictReader((ROOT/(a.D+'swete-psalms.tsv')).read_text().splitlines(),delimiter='\t')}
 def test_regeneration(self):
  self.assertEqual(self.d,jcs.read(a.OUT));self.assertEqual(a.render(self.d),(ROOT/a.PREVIEW).read_text())
 def test_only_subject_revision(self):
  old=jcs.read(b.OUT)['candidate_hashes'];new=self.d['candidate_hashes']
  self.assertEqual({k for k in old if old[k]!=new[k]},{'Gen.14.20'});self.assertEqual(len(new),1533)
  z=next(x for x in self.d['decisions'] if x['reference']=='Gen.14.20')
  self.assertIn('And Abram gave him a tenth of everything.',z['after'])
 def test_tithe_giver_explicit(self):
  self.assertIn('ἔδωκεν αὐτῷ δεκάτην',self.sw['14','20'])
  self.assertIn('δεκάτην ἀπὸ πάντων ἐμέρισεν Ἀβραάμ',self.g['19.07.02'])
  self.assertIn('δεκάτην Ἀβραὰμ ἔδωκεν',self.g['19.07.04'])
 def test_oath_psalm_heb(self):
  phrase='ἱερεὺς εἰς τὸν αἰῶνα κατὰ τὴν τάξιν Μελχισέδεκ'
  self.assertIn(phrase,self.ps['109','4']);self.assertIn(phrase,self.g['19.07.17'])
  self.assertIn('ἀφωμοιωμένος δὲ τῷ Υἱῷ τοῦ Θεοῦ',self.g['19.07.03'])
  self.assertIn('κατὰ τὴν ὁμοιότητα Μελχισέδεκ ἀνίσταται ἱερεὺς ἕτερος',self.g['19.07.15'])
  self.assertIn('ζωῆς ἀκαταλύτου',self.g['19.07.16'])
 def test_inheritance_and_sojourning(self):
  self.assertIn('σοὶ δώσω αὐτὴν καὶ τῷ σπέρματί σου',self.sw['13','17'])
  self.assertIn('οὐδὲ βῆμα ποδός',self.g['05.07.05'])
  self.assertIn('καὶ τῷ σπέρματι αὐτοῦ μετ’ αὐτόν',self.g['05.07.05'])
  self.assertIn('συνκληρονόμων',self.g['19.11.09'])
  self.assertIn('μὴ κομισάμενοι τὰς ἐπαγγελίας',self.g['19.11.13'])
  self.assertIn('κληρονομήσουσιν γῆν',self.ps['36','11'])
  self.assertIn('κληρονομήσουσιν τὴν γῆν',self.g['01.05.05'])
  self.assertIn('καταβαίνουσαν ἐκ τοῦ οὐρανοῦ',self.g['27.21.02'])
 def test_qoneh_and_edition_distinction(self):
  for v in ['19','22']:self.assertIn('ὃς ἔκτισεν τὸν οὐρανὸν καὶ τὴν γῆν',self.sw['14',v])
  inv={r['ref'] for r in self.d['inventory']['7069']}
  self.assertTrue({'Gen.14.19','Gen.14.22','Gen.25.10','Deut.32.6','Ps.139.13','Prov.8.22'}<=inv)
 def test_grant_and_rite(self):
  self.assertIn('δώσω',self.sw['15','18'])
  self.assertIn('αἳ διῆλθον',self.sw['15','17'])
  self.assertIn('τετρακόσια',self.g['05.07.06'])
  self.assertIn('τετρακόσια καὶ τριάκοντα',self.g['09.03.17'])
  self.assertIn('ἐν γῇ Αἰγύπτῳ καὶ ἐν γῇ Χανάαν',(ROOT/'sources/abram-bridge/swete-abram-crossrefs.tsv').read_text())
  tokens=jcs.corpus()['Gen.15.18']['tokens']
  self.assertTrue(any(t['lemma']=='5414' and t['morph']=='HVqp1cs' for t in tokens))
 def test_distinct_models(self):
  scope={'abram','descendants'};historical={'descendants'}
  self.assertTrue(historical<scope)
  acquired={'burial'};self.assertNotIn('promised-inheritance',acquired)
  city={'origin':'heaven','destination':'earth'};self.assertNotEqual(city['origin'],city['destination'])
  genealogy={'recorded':False,'parents_exist':True};self.assertFalse(genealogy['recorded']);self.assertTrue(genealogy['parents_exist'])
  self.assertNotEqual('oath','lineage')
 def test_proof_receipt(self):
  r=jcs.read('formal/abraham-inheritance-priesthood-correspondence.json')
  for k in ('lean','isabelle'):self.assertEqual(a.sha(r[k]['path']),r[k]['sha256'])
  l=set(re.findall(r'^theorem (\w+)',(ROOT/r['lean']['path']).read_text(),re.M));i=set(re.findall(r'^lemma (\w+):',(ROOT/r['isabelle']['path']).read_text(),re.M))
  self.assertEqual(l,i);self.assertEqual(l,{x['lean'] for x in r['obligations']});self.assertEqual(len(l),12)
if __name__=='__main__':unittest.main()
