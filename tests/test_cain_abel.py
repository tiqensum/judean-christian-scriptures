import csv,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import cain_abel as c
import seed_spirit_faith as ssf
import jcs,translation_closure as tc
class CainAbelTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=c.generate();cls.g=dict(l.split(' ',1) for l in (ROOT/(c.D+'greek-selected.txt')).read_text().splitlines())
  cls.sw={(x['chapter'],x['verse']):x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 def test_regeneration(self):
  self.assertEqual(self.d,jcs.read(c.OUT));self.assertEqual(c.render(self.d),(ROOT/c.PREVIEW).read_text())
 def test_lexical_inventory(self):
  inv=self.d['inventory'];self.assertEqual({x['ref'] for x in inv['8669']},{'Gen.3.16','Gen.4.7','Song.7.11'})
  self.assertEqual(len(inv['7613']),14);self.assertEqual(len(inv['8159']),15);self.assertEqual(len(inv['7257']),30)
 def test_distinct_source_readings(self):
  self.assertIn('διέλῃς',self.sw['4','7']);self.assertIn('Διέλθωμεν',self.sw['4','8'])
  tokens=jcs.corpus()['Gen.4.7']['tokens']
  bylemma={t['lemma']:t['morph'] for t in tokens}
  self.assertEqual(bylemma['2403 b'],'HNcfsa');self.assertEqual(bylemma['7257'],'HVqrmsa');self.assertEqual(bylemma['4910'],'HVqi2ms')
 def test_faith_works_and_warning(self):
  self.assertIn('Πίστει πλείονα θυσίαν',self.g['19.11.04'])
  self.assertIn('τὰ ἔργα αὐτοῦ πονηρὰ',self.g['23.03.12'])
  self.assertIn('τίκτει ἁμαρτίαν',self.g['20.01.15'])
  self.assertIn('Μὴ οὖν βασιλευέτω ἡ ἁμαρτία',self.g['06.06.12'])
 def test_vengeance_forgiveness_expression(self):
  x='ἑβδομηκοντάκις ἑπτά'
  self.assertIn(x,self.sw['4','24']);self.assertIn(x,self.g['01.18.22']);self.assertIn('κρεῖττον λαλοῦντι παρὰ τὸν Ἄβελ',self.g['19.12.24'])
 def test_one_revision(self):
  old=jcs.read(ssf.OUT)['candidate_hashes'];new=self.d['candidate_hashes'];self.assertEqual({k for k in old if new[k]!=old[k]},{'Gen.4.7'});self.assertEqual(len(new),1533)
  self.assertEqual(self.d['release'],'BLOCKED')
 def test_kernel_receipt(self):
  a=jcs.read('formal/cain-abel-correspondence.json')
  for x in ('lean','isabelle'):self.assertEqual(c.sha(a[x]['path']),a[x]['sha256'])
  self.assertEqual(len(a['obligations']),14)
if __name__=='__main__':unittest.main()
