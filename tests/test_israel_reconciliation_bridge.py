import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,israel_reconciliation_bridge as b
class IsraelReconciliationTests(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_scope_and_alignment(self):
  p=jcs.read('evidence/genesis-32-34-bridge.json')
  self.assertEqual((len(p['draft_sha256']),len(p['anchors']),len(p['correspondence']),len(p['phrase_checks'])),(84,182,216,22))
  self.assertEqual((p['swete_alignment']['Gen.32.1'],p['swete_alignment']['Gen.32.31'],p['swete_alignment']['Gen.33.4']),('Gen.31.55','Gen.32.30','Gen.33.4'))
  self.assertEqual(len(set(p['swete_alignment'].values())),84)
 def test_distinctions(self):
  d={r[0]:r for c in (32,33,34) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.32.2':'messengers of God','Gen.32.4':'sent messengers','Gen.32.25':'a man wrestled','Gen.32.29':'Israel','Gen.32.31':'my life has been rescued','Gen.33.4':'kissed him','Gen.33.11':'my blessing','Gen.34.2':'violated her','Gen.34.7':'outrage in Israel','Gen.34.13':'deceitfully','Gen.34.29':'took captive'}.items():self.assertIn(phrase,d[ref][1])
  for ref in ('Gen.32.11','Gen.32.21','Gen.33.18','Gen.34.25'):self.assertTrue(d[ref][3])
  self.assertEqual(len(jcs.release_errors(jcs.validate())),1533)
