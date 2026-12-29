import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,inheritance_succession_bridge as b
class TestInheritanceSuccession(unittest.TestCase):
 def test_exact_regeneration(self):
  for f,v in b.generate().items():self.assertEqual((jcs.ROOT/f).read_text(),v)
 def test_scope(self):
  p=jcs.read('evidence/genesis-23-25-bridge.json')
  self.assertEqual(len(p['draft_sha256']),121)
  self.assertEqual(len(p['anchors']),110)
  self.assertEqual(len(p['correspondence']),142)
  self.assertEqual(len(p['phrase_checks']),15)
 def test_distinctions(self):
  d={r[0]:r[1] for c in (23,24,25) for r in jcs.drafts_for(c)}
  for ref,phrase in {'Gen.23.4':'resident alien','Gen.23.18':"Abraham's purchase",'Gen.24.8':'not willing','Gen.24.58':'I will go','Gen.25.6':'gave gifts','Gen.25.9':'Isaac and Ishmael','Gen.25.23':'Two nations','Gen.25.34':'despised the birthright'}.items():self.assertIn(phrase,d[ref])
