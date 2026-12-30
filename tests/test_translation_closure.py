import collections,csv,hashlib,io,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,translation_closure as tc
class TestTranslationClosure(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=tc.generate();cls.rows={x['reference']:x for x in cls.d['decisions']};cls.c=jcs.corpus();cls.baseline={x['verse']:x for x in jcs.validate(cls.c)}
 def test_deterministic_regeneration(self):
  self.assertEqual(self.d,jcs.read(tc.P));self.assertEqual(tc.render(self.d),(jcs.ROOT/tc.PREVIEW).read_text())
 def test_complete_queue_and_alternatives(self):
  old=jcs.read('evidence/genesis-reconciliation.json');inventory={x['reference']:x for x in old['alternate_inventory']};self.assertEqual(set(self.rows),set(inventory));self.assertEqual(len(self.rows),309);self.assertEqual(sum(len(x['original_alternatives']) for x in self.rows.values()),380)
  self.assertEqual(self.d['metrics']['prior_dispositions_reviewed'],{'deferred_verse_review':238,'bounded_open':17,'targeted_family_review_other_alternatives_pending':54})
  for r,x in self.rows.items():self.assertEqual(x['original_alternatives'],inventory[r]['alternatives']);self.assertTrue(x['basis'] and x['reopening_rule'])
 def test_exact_overlay_and_immutable_base(self):
  old={p['reference']:p for p in jcs.read('evidence/genesis-reconciliation.json')['patches']};all_hashes=self.d['candidate_hashes'];self.assertEqual(set(all_hashes),set(self.baseline));self.assertEqual(len(all_hashes),1533)
  for r,q in self.baseline.items():
   v=old[r]['after'] if r in old else q['candidate']
   if r in self.rows:
    x=self.rows[r];self.assertEqual(x['base_candidate_sha256'],q['candidate_sha256']);self.assertEqual(x['inherited_candidate_sha256'],jcs.digest(v));self.assertEqual(v,x['before'])
    for p in x['patches']:self.assertEqual(v.count(p['before']),1);v=v.replace(p['before'],p['after'])
    self.assertEqual(v,x['after'])
   self.assertEqual(jcs.digest(v),all_hashes[r])
 def test_source_pins_and_native_numbering(self):
  sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader(io.StringIO((jcs.ROOT/tc.SW).read_text()),delimiter='\t')};self.assertEqual(hashlib.sha256((jcs.ROOT/tc.SW).read_bytes()).hexdigest(),tc.PIN);self.assertEqual(len(sw),1535)
  for r,x in self.d['source_rows'].items():
   self.assertEqual(x['hebrew_token_ids'],[t['id'] for t in self.c[r]['tokens']]);self.assertEqual(x['hebrew_main_text_sha256'],jcs.digest(' '.join(t['display'] for t in self.c[r]['tokens'])));self.assertEqual(x['swete_text_sha256'],jcs.digest(sw[x['swete_native_ref']]))
  self.assertEqual(tc.native('Gen.32.1'),'31.55');self.assertEqual(self.d['source_rows']['Gen.32.11']['swete_native_ref'],'32.10');self.assertEqual(self.d['source_rows']['Gen.32.33']['swete_native_ref'],'32.32')
  self.assertIn('ἐξιλάσομαι',sw['32.20'].lower());self.assertIn('ἱκανοῦσαί',sw['32.10']);self.assertIn('ἑβδομήκοντα πέντε',sw['46.27'])
 def test_semantic_controls(self):
  a=self.rows
  for v in ('1.20','1.24','2.7','2.19','9.10'):self.assertIn('living being',a['Gen.'+v]['after'])
  self.assertIn('surely die',a['Gen.2.17']['after']);self.assertIn('surely not die',a['Gen.3.4']['after'])
  for v in ('4.3','4.4','4.5'):self.assertIn('offering',a['Gen.'+v]['after'])
  for v in ('17.7','17.13','17.19','9.16'):self.assertIn('enduring covenant',a['Gen.'+v]['after'])
  for v in ('17.8','48.4'):self.assertIn('enduring possession',a['Gen.'+v]['after'])
  self.assertIn('offspring',a['Gen.3.15']['after']);self.assertIn('strike',a['Gen.3.15']['after']);self.assertEqual(a['Gen.3.15']['after'].count('strike'),2)
  self.assertEqual(a['Gen.50.17']['after'].count('forgive the transgression'),2)
  self.assertIn('gift going ahead',a['Gen.32.21']['after']);self.assertIn('his distress',a['Gen.42.21']['after'])
 def test_adverse_witnesses_and_release(self):
  for v in ('1.2','2.2','3.15','4.7','4.8','6.2','6.3','15.6','16.13','19.24','22.18','35.18','44.30','47.21','47.31','49.10'):
   self.assertEqual(self.rows['Gen.'+v]['disposition'],'bounded_open_candidate')
  self.assertEqual(self.d['supplemental_variants'][0]['reference'],'Gen.46.27');self.assertEqual(self.d['release'],'BLOCKED');self.assertEqual(self.d['metrics']['human_approved'],0);self.assertEqual(len(jcs.release_errors(list(self.baseline.values()))),1533)
