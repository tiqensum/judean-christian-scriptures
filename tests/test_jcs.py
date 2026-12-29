import copy, sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import jcs
import lexical_probes
class TestJCS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c=jcs.corpus()
        cls.records=jcs.validate(cls.c)
    def test_full_source(self):
        self.assertEqual(len(self.c),1533)
        self.assertEqual(len({r.split(".")[1] for r in self.c}),50)
        self.assertIn("Gen.50.26",self.c)
    def test_contiguous_pilot(self):
        self.assertEqual([r["verse"] for r in self.records],[v for v in self.c if v.startswith(("Gen.1.","Gen.2.","Gen.3.","Gen.4.","Gen.5.","Gen.6.","Gen.7.","Gen.8.","Gen.9.","Gen.10.","Gen.11.","Gen.12.","Gen.13.","Gen.14.","Gen.15.","Gen.16.","Gen.17.","Gen.18.","Gen.19.","Gen.20.","Gen.21.","Gen.22.","Gen.23.","Gen.24.","Gen.25.","Gen.26.","Gen.27.","Gen.28.","Gen.29.","Gen.30.","Gen.31."))])
        self.assertEqual(self.records[-1]["verse"],"Gen.31.54")
    def test_pin(self):
        self.assertEqual(jcs.verify_source()["git_blob_sha1"],"09ac9cab0a47c5fae8d747c2868f1cf50d6d1131")
    def test_pilot(self):
        self.assertEqual(len(jcs.validate(self.c)),928)
    def test_every_draft_blocked(self):
        self.assertEqual(len(jcs.release_errors(self.records)),928)
    def test_lexical_probes(self):
        d=lexical_probes.probe(self.c)
        self.assertEqual(d,jcs.read("lexicon/genesis-lexical-probes.json"))
        self.assertTrue({"Gen.1.20","Gen.1.24","Gen.2.7","Gen.2.19"}.issubset({h["verse"] for h in d["nephesh_chayyah_adjacent_candidates"]}))
        shuf=next(q for q in d["queries"] if q["id"]=="shuf")
        self.assertEqual([h["verse"] for h in shuf["hits"]],["Gen.3.15","Gen.3.15"])
    def test_genealogy_totals(self):
        import re
        d={v[0]:v[1] for v in jcs.drafts_for(5)}
        for start in [3,6,9,12,15,18,21,25,28]:
            def number(v):
                return int(re.search(r"\d+",d[f"Gen.5.{v}"]).group())
            # Lamech's naming passage interrupts the usual three-verse pattern.
            after=start+2 if start==28 else start+1
            total=after+1
            self.assertEqual(number(start)+number(after),number(total),f"Gen.5.{start}")
    def test_fake_approval_status_not_enough(self):
        r=copy.deepcopy(self.records[0]);r["model"]["status"]="approved";r["verify"]["state"]="verified"
        self.assertEqual(jcs.release_errors([r]),[r["verse"]])
    def test_stale_review_blocked(self):
        r=copy.deepcopy(self.records[0]);r["model"]["status"]="approved";v=r["verify"];v["state"]="verified";v["independent_human_review"]={"reviewer_id":"test-fixture","independent":True,"evidence_locators":["fixture"],"reasoning":"fixture","candidate_sha256":"stale","source_blob_sha1":r["source_blob_sha1"]};v["variant_review"]={"witnesses":["fixture"],"reasoning":"fixture","complete":True,"candidate_sha256":r["candidate_sha256"]};v["approval"]={"reviewer_id":"test-fixture","candidate_sha256":r["candidate_sha256"],"source_blob_sha1":r["source_blob_sha1"],"approved":True}
        self.assertEqual(jcs.release_errors([r]),[r["verse"]])
if __name__=="__main__": unittest.main()
