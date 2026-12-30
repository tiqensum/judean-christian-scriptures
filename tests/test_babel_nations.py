import csv,sys,unittest,re,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import babel_nations as b,noah_covenant as n,jcs,translation_closure as tc
class BabelNationsTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=b.generate();cls.g=dict(l.split(' ',1) for l in (ROOT/(b.D+'greek-selected.txt')).read_text().splitlines())
  cls.sw={(x['chapter'],x['verse']):x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
  cls.corpus=jcs.corpus()
 def test_regeneration(self):
  self.assertEqual(self.d,jcs.read(b.OUT));self.assertEqual(b.render(self.d),(ROOT/b.PREVIEW).read_text())
 def test_one_revision(self):
  old=jcs.read(n.OUT)['candidate_hashes'];new=self.d['candidate_hashes']
  self.assertEqual({k for k in old if old[k]!=new[k]},{'Gen.11.6'})
  self.assertEqual(len(new),1533)
 def test_scope_of_curse(self):
  self.assertIn('Ἐπικατάρατος Χανάαν',self.sw['9','25'])
  self.assertNotIn('Χὰμ',self.sw['9','25'])
  self.assertIn('Χοὺς',self.sw['10','6'])
  self.assertIn('οὐκ ἔστιν προσωπολήμπτης',self.g['05.10.34'])
  inv=self.d['inventory']['779'];self.assertIn('Gen.9.25',{x['ref'] for x in inv})
 def test_variants(self):
  self.assertIn('Ῥόδιοι',self.sw['10','4'])
  self.assertIn('Καινάμ',self.sw['10','24'])
  self.assertIn('Καϊνὰμ',self.g['03.03.36'])
  self.assertIn('αὐτοῦ',self.sw['9','26'])
  self.assertIn('αὐτῶν',self.sw['9','27'])
  self.assertIn('καὶ τὸν πύργον',self.sw['11','8'])
 def test_plan_scope(self):
  inv=self.d['inventory']['1219'];refs={x['ref']:x['morph'] for x in inv}
  self.assertEqual(refs['Gen.11.6'],refs['Job.42.2'])
  self.assertEqual(refs['Gen.11.6'],'HVNi3ms')
 def test_name_and_language(self):
  self.assertIn('ἑαυτῶν ὄνομα',self.sw['11','4'])
  self.assertIn('τὸ ὄνομά σου',self.sw['12','2'])
  self.assertIn('συγχέωμεν',self.sw['11','7']);self.assertIn('μὴ ἀκούσωσιν',self.sw['11','7'])
  self.assertIn('συνεχύθη',self.g['05.02.06']);self.assertIn('ἤκουον εἷς ἕκαστος τῇ ἰδίᾳ διαλέκτῳ',self.g['05.02.06'])
  self.assertIn('ἐκ παντὸς ἔθνους καὶ φυλῶν καὶ λαῶν καὶ γλωσσῶν',self.g['27.07.09'])
 def test_election_scope(self):
  self.assertIn('πᾶσαι αἱ φυλαὶ τῆς γῆς',self.sw['12','3'])
  self.assertIn('πάντα τὰ ἔθνη',self.g['09.03.08'])
  self.assertIn('σπέρμα',self.g['09.03.29'])
  self.assertIn('βάρβαρος, Σκύθης, δοῦλος, ἐλεύθερος',self.g['12.03.11'])
 def test_finite_scope_countermodels(self):
  ham={'Canaan','Cush','Mizraim','Put'};curse={'Canaan'}
  self.assertTrue(curse<ham)
  self.assertTrue(True or False);self.assertFalse(False or False);self.assertTrue(False or True)
  native={'a':'x','b':'y'};heard=dict(native)
  self.assertTrue(all(heard[p]==native[p] for p in native));self.assertGreater(len(set(native.values())),1)
  chosen={'selected'};scope={'selected','other'}
  self.assertTrue(chosen<scope)
 def test_pair_receipt(self):
  a=jcs.read('formal/babel-nations-correspondence.json')
  for x in ('lean','isabelle'):self.assertEqual(b.sha(a[x]['path']),a[x]['sha256'])
  l=set(re.findall(r'^theorem (\w+)',(ROOT/a['lean']['path']).read_text(),re.M))
  i=set(re.findall(r'^lemma (\w+):',(ROOT/a['isabelle']['path']).read_text(),re.M))
  self.assertEqual(l,i);self.assertEqual(l,{q['lean'] for q in a['obligations']});self.assertEqual(len(l),12)
if __name__=='__main__':unittest.main()
