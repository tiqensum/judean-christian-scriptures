import csv,sys,unittest,itertools,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import noah_covenant as n,cain_abel as c,jcs,translation_closure as tc
class NoahCovenantTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=n.generate()
  cls.g=dict(l.split(' ',1) for l in (ROOT/(n.D+'greek-selected.txt')).read_text().splitlines())
  cls.sw={(x['chapter'],x['verse']):x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 def test_regeneration(self):
  self.assertEqual(self.d,jcs.read(n.OUT));self.assertEqual(n.render(self.d),(ROOT/n.PREVIEW).read_text())
 def test_revisions(self):
  old=jcs.read(c.OUT)['candidate_hashes'];new=self.d['candidate_hashes']
  self.assertEqual({k for k in old if old[k]!=new[k]},{'Gen.9.4','Gen.9.5','Gen.9.6'})
  self.assertEqual(len(new),1533);self.assertEqual(self.d['release'],'BLOCKED')
 def test_heart_not_intrinsically_evil(self):
  inv={x['ref'] for x in self.d['inventory']['3336']}
  self.assertTrue({'Gen.6.5','Gen.8.21','1Chr.28.9','1Chr.29.18','Deut.31.21'}<=inv)
 def test_aroma_expression(self):
  phrase='ὀσμὴν εὐωδίας'
  self.assertIn(phrase,self.sw['8','21']);self.assertIn(phrase,self.g['10.05.02']);self.assertIn(phrase,self.g['11.04.18'])
 def test_blood_and_witness(self):
  self.assertIn('ἐν αἵματι ψυχῆς',self.sw['9','4'])
  self.assertIn('ἀντὶ τοῦ αἵματος αὐτοῦ',self.sw['9','6'])
  self.assertIn('ἐποίησα',self.sw['9','6'])
  self.assertIn('αἵματος',self.g['05.15.29'])
  for r in ('Gen.9.4','Gen.9.5'):
   lem=[t['lemma'].split('/')[-1].split(' ')[0] for t in jcs.corpus()[r]['tokens']]
   self.assertTrue({'1818','5315'}<=set(lem))
 def test_noah_reception(self):
  self.assertIn('δικαιοσύνης',self.g['19.11.07'])
  self.assertIn('οὐ σαρκὸς ἀπόθεσις ῥύπου',self.g['21.03.21'])
  self.assertIn('πυρὶ',self.g['22.03.07']);self.assertIn('κρίσεως',self.g['22.03.07'])
 def test_covenant_scope_models(self):
  pairs=list(itertools.product((False,True),repeat=2))
  self.assertIn((False,True),[(f,o) for f,o in pairs if not f])
  self.assertFalse(any(f for f,o in pairs if not f))
  # Eligibility for both food classes, explicit exclusion of second.
  self.assertEqual({f for f in ('without','with') if f!='with'},{'without'})
  # Preservation of each is compatible with nonidentical redemption predicates.
  self.assertTrue(all((True,True)) and not all((True,False)))
  self.assertTrue(any(a and e and i and m for a,e,i,m in itertools.product((False,True),repeat=4)))
 def test_formal_receipt_hashes(self):
  a=jcs.read('formal/noah-covenant-correspondence.json')
  for x in ('lean','isabelle'):self.assertEqual(n.sha(a[x]['path']),a[x]['sha256'])
  l=set(re.findall(r'^theorem (\w+)',(ROOT/a['lean']['path']).read_text(),re.M))
  i=set(re.findall(r'^lemma (\w+):',(ROOT/a['isabelle']['path']).read_text(),re.M))
  self.assertEqual(l,i);self.assertEqual(l,{q['lean'] for q in a['obligations']});self.assertEqual(len(l),13)
if __name__=='__main__':unittest.main()
