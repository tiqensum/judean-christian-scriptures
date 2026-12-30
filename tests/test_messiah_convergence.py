import itertools,re,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,messiah_convergence as mc,inheritance_life_judgment as prior
class MessiahConvergence(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=mc.generate()
 def test_replay(self):
  self.assertEqual(self.d,jcs.read('evidence/messiah-convergence.json'));self.assertEqual(self.d['metrics'],{'groups':13,'distinct_references':670,'witness_uses':723})
  self.assertEqual(self.d['source_selection'],{'hebrew_rows':76,'greek_rows':547,'swete_rows':22,'daniel_versions':2,'exact_overlaps':224,'greek_exact_overlaps':192})
 def test_origin(self):
  m=self.d['conditional_models']['origin'];self.assertEqual(m['evaluations'],64)
  for r in m['rows']:
   a,p,e,n=r['bridges'];v=[]
   for act,exist in itertools.product((False,True),repeat=2):
    if a and p and not act:continue
    if e and act and not exist:continue
    if n and exist:continue
    v.append([act,exist])
   self.assertEqual(v,r['viable']);self.assertEqual(r['conflict'],all(r['bridges']))
 def test_convergence(self):
  m=self.d['conditional_models']['convergence'];self.assertEqual(m['evaluations'],256)
  for r in m['rows']:
   a,b,c,d=r['bridges'];v=[]
   for deathless,priest,intercedes,done in itertools.product((False,True),repeat=4):
    if a and not deathless:continue
    if b and deathless and not priest:continue
    if c and priest and not intercedes:continue
    if d and intercedes and not done:continue
    v.append([deathless,priest,intercedes,done])
   self.assertTrue(v);self.assertEqual(v,r['viable']);self.assertEqual(r['forces_receipt'],all(r['bridges']))
 def test_other_cases(self):
  m=self.d['conditional_models'];self.assertEqual(m['agency']['viable'],[[False,True,False],[False,True,True]]);self.assertIn([True,False,False],m['glory']['viable']);self.assertIn([True,True,True],m['glory']['viable']);self.assertEqual(m['mortality']['viable'],[[True,False,True,False],[True,False,True,True]]);self.assertEqual(m['authority']['viable'],[[True,True,False],[True,True,True]])
 def test_diagnostic_phrases(self):
  probes={'03.01.35':'διὸ καὶ τὸ γεννώμενον ἅγιον κληθήσεται Υἱὸς Θεοῦ','04.01.01':'Θεὸς ἦν ὁ Λόγος','04.01.03':'πάντα δι’ αὐτοῦ ἐγένετο','04.01.14':'ὁ Λόγος σὰρξ ἐγένετο','04.01.18':'μονογενὴς Θεὸς','04.05.26':'τῷ Υἱῷ ἔδωκεν ζωὴν','04.06.62':'ὅπου ἦν τὸ πρότερον','04.08.58':'πρὶν Ἀβραὰμ γενέσθαι ἐγὼ εἰμί','04.10.30':'ἕν ἐσμεν','04.17.05':'ᾗ εἶχον πρὸ τοῦ τὸν κόσμον εἶναι','04.17.24':'ἠγάπησάς με πρὸ καταβολῆς κόσμου','04.20.17':'Θεόν μου καὶ Θεὸν ὑμῶν','04.20.28':'Ὁ Κύριός μου καὶ ὁ Θεός μου','06.06.09':'οὐκέτι ἀποθνῄσκει','07.15.28':'ὁ Υἱὸς ὑποταγήσεται','11.02.09':'ὁ Θεὸς αὐτὸν ὑπερύψωσεν','12.01.16':'τὰ ὁρατὰ καὶ τὰ ἀόρατα','12.01.17':'αὐτός ἐστιν πρὸ πάντων','15.03.16':'Ὃς ἐφανερώθη ἐν σαρκί','19.01.10':'τὴν γῆν ἐθεμελίωσας','19.02.14':'παραπλησίως μετέσχεν τῶν αὐτῶν','19.05.08':'ἔμαθεν ἀφ’ ὧν ἔπαθεν τὴν ὑπακοήν','19.05.09':'αἴτιος σωτηρίας αἰωνίου','19.07.25':'πάντοτε ζῶν εἰς τὸ ἐντυγχάνειν','21.01.20':'προεγνωσμένου μὲν πρὸ καταβολῆς κόσμου','27.01.18':'ἐγενόμην νεκρὸς','01.28.18':'Ἐδόθη μοι πᾶσα ἐξουσία','Swete:25-ps.tsv.109.3':'πρὸ ἑωσφόρου ἐξεγέννησά σε','Swete:47-isa.tsv.9.6':'Μεγάλης βουλῆς ἄγγελος','OG:dan.7.13':'ὡς παλαιὸς ἡμερῶν παρῆν','Theodotion:dan-th.7.13':'ἕως τοῦ παλαιοῦ τῶν ἡμερῶν ἔφθασεν'}
  for r,p in probes.items():self.assertIn(prior.norm(p),prior.norm(self.d['witnesses'][r]['text']),r)
 def test_pairs_and_release(self):
  l=re.findall(r'^theorem (\w+)',Path('formal/MessiahConvergence.lean').read_text(),re.M);i=re.findall(r'^lemma (\w+)',Path('formal/Messiah_Convergence.thy').read_text(),re.M);p=jcs.read('formal/messiah-convergence-correspondence.json')['pairs'];self.assertEqual(l,i);self.assertEqual(l,[r['lean'].split('.')[-1] for r in p]);self.assertEqual(i,[r['isabelle'].split('.')[-1] for r in p]);self.assertEqual(self.d['translation_release'],'BLOCKED');self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
