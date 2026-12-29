import unittest,sys,hashlib,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,reconcile_genesis as r,reconcile_witnesses as w
class TestGenesisReconciliation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=r.generate()
  cls.base={a['verse']:a for a in jcs.validate(jcs.corpus())}
  cls.witness=w.generate()
 def test_exact_selected_occurrences(self):
  self.assertEqual(self.data,jcs.read('evidence/genesis-reconciliation.json'))
  rows=self.data['classifications'];self.assertEqual(len(rows),310)
  self.assertEqual(len({a['token']['id'] for a in rows}),310)
  self.assertEqual(len({a['family'] for a in rows}),17)
  self.assertEqual(collections.Counter(a['disposition'] for a in rows),{'context_preferred':275,'bounded_open':35})
  for a in rows:
   self.assertEqual(a['base_candidate_sha256'],self.base[a['reference']]['candidate_sha256'])
   self.assertEqual(a['approval'],'BLOCKED')
 def test_repeated_tokens_not_equated(self):
  rows=[a for a in self.data['classifications'] if a['reference']=='Gen.49.33' and a['family']=='asaph']
  self.assertEqual({a['context_class'] for a in rows},{'draw_feet','gathered_to_people'})
  rows=[a for a in self.data['classifications'] if a['reference']=='Gen.44.30' and a['family']=='nephesh']
  self.assertEqual({a['context_class'] for a in rows},{'father_attachment','son_attachment'})
  self.assertTrue(all(a['disposition']=='bounded_open' for a in rows))
 def test_patches_hash_bound_and_not_committed_as_base(self):
  self.assertEqual(len(self.data['patches']),8)
  for p in self.data['patches']:
   self.assertEqual(p['before'],self.base[p['reference']]['candidate'])
   self.assertEqual(p['base_sha256'],self.base[p['reference']]['candidate_sha256'])
   self.assertEqual(p['after_sha256'],hashlib.sha256(p['after'].encode()).hexdigest())
   self.assertNotEqual(p['before'],p['after'])
   self.assertEqual(p['approval'],'BLOCKED')
  self.assertEqual(Path('translation/genesis-reconciliation-preview.md').read_text(),r.preview(self.data))
 def test_no_alternative_silently_dropped(self):
  old=jcs.read('evidence/genesis-review-queue.json')['alternatives']
  new=self.data['alternate_inventory']
  self.assertEqual([{k:a[k] for k in b} for a,b in zip(new,old)],old)
  self.assertEqual(len(new),309)
  self.assertEqual(sum(len(a['alternatives']) for a in new),380)
  self.assertEqual(self.data['human_approved'],0)
  self.assertEqual(self.data['release_status'],'BLOCKED')
 def test_witness_rows_and_adverse_controls(self):
  self.assertEqual(self.witness,jcs.read('evidence/genesis-reconciliation-witnesses.json'))
  self.assertEqual(len(self.witness['groups']),7)
  self.assertEqual(sum(len(a['witnesses']) for a in self.witness['groups']),60)
  for g in self.witness['groups']:
   self.assertTrue(g['adverse']);self.assertTrue(g['resolution'])
  for f in ['formal/GenesisReconciliation.lean','formal/Genesis_Reconciliation.thy']:
   self.assertTrue(Path(f).exists())
