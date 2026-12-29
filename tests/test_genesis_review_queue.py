import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,genesis_review_queue as q
class TestGenesisReviewQueue(unittest.TestCase):
 def test_regenerated_queue_and_coverage(self):
  a=q.generate();self.assertEqual(a,jcs.read('evidence/genesis-review-queue.json'))
  self.assertEqual((a['verse_count'],a['blocked_count'],a['alternate_verse_count'],a['alternative_count']),(1533,1533,309,380))
  self.assertEqual({x['id']:x['count'] for x in a['groups']}['ruach'],11)
  self.assertEqual({x['id']:x['count'] for x in a['groups']}['shiloh'],1)
 def test_ruach_contexts_not_word_to_english_approval(self):
  a=jcs.read('evidence/genesis-review-queue.json');r=next(x for x in a['groups'] if x['id']=='ruach')
  self.assertEqual(r['status'],'REVIEW_PENDING')
  self.assertEqual(set(q.RUACH),{x['reference'] for x in r['hits']})
