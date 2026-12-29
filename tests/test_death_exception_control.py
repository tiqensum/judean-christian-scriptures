import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import jcs,death_exception_control as c
class TestDeathExceptionControl(unittest.TestCase):
 def test_exact_supplement(self):
  d=c.generate();self.assertEqual(d,jcs.read('evidence/death-exception-control.json'))
  self.assertEqual((len(d['groups']),d['distinct_references'],d['witness_uses']),(3,40,41))
  self.assertEqual(d['release'],'BLOCKED')
  first=d['groups'][0]
  self.assertIn('so as not to see death',first['observations'])
  self.assertIn('remain',first['reopen'])
  self.assertIn('Elijah',first['reopen'])
