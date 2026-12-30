import re,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import divine_sonship as ds
import jcs
import sonship_adversary as sa

class DivineSonshipTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=ds.generate();cls.g=dict(l.split(' ',1) for l in (ROOT/(ds.D+'greek-selected.txt')).read_text().splitlines())
 def test_reproducibility(self):
  self.assertEqual(self.d,jcs.read(ds.OUT))
  self.assertEqual(ds.render(self.d),(ROOT/ds.PREVIEW).read_text())
 def test_scope(self):
  m=self.d['metrics']
  self.assertEqual(m['greek_source_verse_rows_scanned'],7943)
  self.assertEqual(m['greek_selected_rows'],1186)
  self.assertEqual(m['exact_overlap_with_037_greek'],357)
  self.assertEqual(m['reviewed_genesis_verses'],27)
  self.assertEqual(m['bounded_open'],9)
 def test_johannine_exact_contrast(self):
  g=self.g
  self.assertIn('οὐ δύναται ἁμαρτάνειν',g['23.03.09'])
  self.assertIn('σπέρμα αὐτοῦ ἐν αὐτῷ μένει',g['23.03.09'])
  self.assertIn('τηρεῖ αὐτόν',g['23.05.18'])
  self.assertNotIn('ἑαυτόν',g['23.05.18'])
  self.assertIn('ἁμαρτάνοντα',g['23.05.16'])
  self.assertIn('νῦν τέκνα Θεοῦ ἐσμεν',g['23.03.02'])
 def test_son_before_completion(self):
  g=self.g
  self.assertIn('καίπερ ὢν Υἱός',g['19.05.08'])
  self.assertIn('ἔμαθεν',g['19.05.08'])
  self.assertIn('τελειωθεὶς',g['19.05.09'])
  self.assertIn('χωρὶς ἁμαρτίας',g['19.04.15'])
  self.assertIn('τοὺς ἁγιαζομένους',g['19.10.14'])
 def test_present_future_adoption_and_gender(self):
  g=self.g
  self.assertIn('υἱοθεσίας',g['06.08.15'])
  self.assertIn('υἱοθεσίαν',g['06.08.23'])
  self.assertIn('σώματος',g['06.08.23'])
  self.assertIn('θείας κοινωνοὶ φύσεως',g['22.01.04'])
  self.assertIn('φορέσωμεν',g['07.15.49'])
  self.assertIn('ἀθανασίαν',g['07.15.53'])
  self.assertIn('μόνος ἔχων ἀθανασίαν',g['15.06.16'])
 def test_seed_and_promise(self):
  g=self.g
  self.assertIn('σπέρμα',g['09.03.16'])
  self.assertIn('σπέρμα',g['09.03.29'])
  self.assertIn('ἐλογίσθη',g['06.04.03'])
  self.assertIn('ἐτελειώθη',g['20.02.22'])
  self.assertIn('Υἱὸς Θεοῦ',g['03.01.35'])
  self.assertIn('ἐκ νεκρῶν',g['05.13.34'])
 def test_models(self):
  f=self.d['conditional_models']
  self.assertEqual(sum(q['tested'] for q in f.values()),92)
  for lane,t in [('abiding',[True,False,True]),('completion',[True,True,True,False]),('adoption',[True,True,False,False]),('life',[True,True,False,True]),('participation',[True,False,True]),('heir',[True,False,False]),('credit',[True,True,False,False])]:
   self.assertIn(t,f[lane]['allowed'])
  for lane,t in [('abiding',[True,True,True]),('absolute_birth',[True,True]),('completion',[True,True,True,True]),('adoption',[True,True,False,True]),('life',[True,True,True,True]),('participation',[True,True,True]),('heir',[True,False,True]),('credit',[True,True,False,True])]:
   self.assertNotIn(t,f[lane]['allowed'])
 def test_release_and_no_artificial_change(self):
  self.assertEqual(self.d['candidate_hashes'],jcs.read(sa.OUT)['candidate_hashes'])
  self.assertEqual(len(self.d['candidate_hashes']),1533)
  self.assertEqual(self.d['release'],'BLOCKED')
  self.assertEqual(self.d['human_approved'],0)
  self.assertTrue(all(x['before_sha256']==x['after_sha256'] for x in self.d['decisions']))
 def test_kernel_pair_identity(self):
  c=jcs.read('formal/divine-sonship-correspondence.json')
  for lang in ('lean','isabelle'):self.assertEqual(ds.sha(c[lang]['path']),c[lang]['sha256'])
  l=re.findall(r'^theorem (\w+)',(ROOT/c['lean']['path']).read_text(),re.M)
  i=re.findall(r'^lemma (\w+)',(ROOT/c['isabelle']['path']).read_text(),re.M)
  self.assertEqual(l,i);self.assertEqual(len(l),17)
if __name__=='__main__':unittest.main()
