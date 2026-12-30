import csv,sys,unittest,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import hagar_agency_election as h,abraham_inheritance_priesthood as a,jcs,translation_closure as tc
class HagarAgencyElectionTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=h.generate();cls.g=dict(l.split(' ',1) for l in (ROOT/(h.D+'greek-selected.txt')).read_text().splitlines())
  cls.sw={(x['chapter'],x['verse']):x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 def test_regeneration(self):
  self.assertEqual(self.d,jcs.read(h.OUT));self.assertEqual(h.render(self.d),(ROOT/h.PREVIEW).read_text())
 def test_revision_scope(self):
  old=jcs.read(a.OUT)['candidate_hashes'];new=self.d['candidate_hashes']
  self.assertEqual({k for k in old if old[k]!=new[k]},{'Gen.16.14','Gen.17.19'})
  self.assertEqual(len(new),1533)
 def test_affliction_root(self):
  m={r['ref']:r['morph'] for r in self.d['inventory']['6031'] if r['ref'] in ('Gen.16.6','Gen.16.9')}
  self.assertEqual(m,{'Gen.16.6':'HC/Vpw3fs/Sp3fs','Gen.16.9':'HC/Vtv2fs'})
  z={r['ref'] for r in self.d['inventory']['6040']}
  self.assertTrue({'Gen.16.11','Exod.3.7'}<=z)
 def test_named_roles_and_seeing(self):
  refs={r['ref'] for r in self.d['inventory']['4397']}
  self.assertTrue({'Gen.16.7','Gen.16.10','Gen.21.17','Exod.3.2','Hag.1.13','Mal.2.7'}<=refs)
  self.assertIn('Πληθύνων πληθυνῶ',self.sw['16','10'])
  self.assertIn('Κυρίου τοῦ λαλοῦντος',self.sw['16','13'])
  self.assertIn('ὁ ἐφιδών με',self.sw['16','13'])
  self.assertIn('θεωρεῖ τὸν πέμψαντά με',self.g['04.12.45'])
  self.assertIn('λαμβάνει τὸν πέμψαντά με',self.g['04.13.20'])
  self.assertIn('μονογενὴς Θεὸς',self.g['04.01.18'])
 def test_indeed_and_hearing(self):
  self.assertIn('Ναί· ἰδοὺ Σάρρα',self.sw['17','19'])
  self.assertIn('ἐπήκουσά σου',self.sw['17','20'])
  self.assertIn('τὴν δὲ διαθήκην μου',self.sw['17','21'])
  self.assertTrue({'Gen.17.19','Gen.42.21','2Sam.14.5'}<={r['ref'] for r in self.d['inventory']['61']})
 def test_edition_and_sign(self):
  self.assertIn('τῇ ἡμέρᾳ τῇ ὀγδόῃ',self.sw['17','14'])
  self.assertIn('σφραγῖδα τῆς δικαιοσύνης τῆς πίστεως',self.g['06.04.11'])
  self.assertIn('περιτομὴ καρδίας ἐν πνεύματι',self.g['06.02.29'])
  self.assertIn('πίστις δι’ ἀγάπης ἐνεργουμένη',self.g['09.05.06'])
  self.assertIn('κατ’ ἐπαγγελίαν κληρονόμοι',self.g['09.03.29'])
 def test_allegory_versus_narrative(self):
  self.assertIn('ἀλληγορούμενα',self.g['09.04.24']);self.assertIn('ἐδίωκεν',self.g['09.04.29'])
  self.assertIn('μετὰ Ἰσαὰκ',self.sw['21','9'])
 def test_finite_controls(self):
  self.assertNotEqual('sender','messenger')
  seed={'ishmael','isaac'};blessing={'ishmael','isaac'};named={'isaac'};sign={'ishmael','isaac','other'}
  self.assertTrue(named<seed<sign and named<blessing)
  self.assertIn('ishmael',blessing-named);self.assertIn('other',sign-seed)
  states=[(outer,heart) for outer in (False,True) for heart in (False,True)];self.assertIn((True,False),states);self.assertIn((False,True),states)
 def test_pair_receipt(self):
  r=jcs.read('formal/hagar-agency-election-correspondence.json')
  for k in ('lean','isabelle'):self.assertEqual(h.sha(r[k]['path']),r[k]['sha256'])
  l=set(re.findall(r'^theorem (\w+)',(ROOT/r['lean']['path']).read_text(),re.M));i=set(re.findall(r'^lemma (\w+):',(ROOT/r['isabelle']['path']).read_text(),re.M))
  self.assertEqual(l,i);self.assertEqual(l,{x['lean'] for x in r['obligations']});self.assertEqual(len(l),12)
if __name__=='__main__':unittest.main()
