import copy, sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs
class TestJCS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c=jcs.corpus()
        cls.records=jcs.read("evidence/genesis-01-ledger.json")["records"]
    def test_full_source(self):
        self.assertEqual(len(self.c),1533)
        self.assertEqual(len({r.split(".")[1] for r in self.c}),50)
        self.assertIn("Gen.50.26",self.c)
    def test_pin(self):
        self.assertEqual(jcs.verify_source()["git_blob_sha1"],"09ac9cab0a47c5fae8d747c2868f1cf50d6d1131")
    def test_pilot(self):
        self.assertEqual(len(jcs.validate(self.c)),31)
    def test_every_draft_blocked(self):
        self.assertEqual(len(jcs.release_errors(self.records)),31)
    def test_fake_approval_status_not_enough(self):
        r=copy.deepcopy(self.records[0]);r["model"]["status"]="approved";r["verify"]["state"]="verified"
        self.assertEqual(jcs.release_errors([r]),[r["verse"]])
    def test_stale_review_blocked(self):
        r=copy.deepcopy(self.records[0]);r["model"]["status"]="approved";v=r["verify"];v["state"]="verified";v["independent_human_review"]={"reviewer_id":"test-fixture","independent":True,"evidence_locators":["fixture"],"reasoning":"fixture","candidate_sha256":"stale","source_blob_sha1":r["source_blob_sha1"]};v["variant_review"]={"witnesses":["fixture"],"reasoning":"fixture","complete":True,"candidate_sha256":r["candidate_sha256"]};v["approval"]={"reviewer_id":"test-fixture","candidate_sha256":r["candidate_sha256"],"source_blob_sha1":r["source_blob_sha1"],"approved":True}
        self.assertEqual(jcs.release_errors([r]),[r["verse"]])
if __name__=="__main__": unittest.main()
