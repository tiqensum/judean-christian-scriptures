import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,shared_seedbed
class TestSharedSeedbed(unittest.TestCase):
    def test_receipt(self):
        packet=shared_seedbed.make()
        self.assertEqual(packet,jcs.read(shared_seedbed.OUT))
        self.assertEqual(len(packet['draft_hashes']),84)
        self.assertEqual(len(packet['cases']),7)
        self.assertEqual({x['id'] for x in packet['premises']},{'HIST','NO_MARRIAGE','NO_SIN'})
        self.assertTrue(all(x['status']=='hypothesis' for x in packet['premises']))
    def test_retained_open_identity(self):
        d={r[0]:r[1] for r in jcs.drafts_for(6)}
        self.assertIn('sons of God',d['Gen.6.2'])
        self.assertIn('Nephilim',d['Gen.6.4'])
    def test_promise_distinctions(self):
        d={r[0]:r[1] for r in jcs.drafts_for(12)}
        self.assertIn('all the families',d['Gen.12.3'])
        self.assertIn('your offspring',d['Gen.12.7'])
        self.assertIn('75 years',d['Gen.12.4'])
        self.assertIn('persons',d['Gen.12.5'])
        self.assertIn('my life',d['Gen.12.13'])
    def test_release_stays_blocked(self):
        records=jcs.validate()
        self.assertEqual(len(records),1084)
        self.assertEqual(len(jcs.release_errors(records)),1084)
