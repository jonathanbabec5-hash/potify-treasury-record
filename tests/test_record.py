import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'src'))
from record import explain, validate

class EvidenceTest(unittest.TestCase):
    def test_pending_remains_pending(self):
        self.assertEqual(validate({'asset':'POTIFY','claim':'example','state':'pending'}),'pending')
    def test_reported_needs_reference(self):
        with self.assertRaises(ValueError):
            validate({'asset':'POTIFY','claim':'example','state':'reported','slot':123})

    def test_explain_reports_only_absent_evidence(self):
        pending = {'asset': 'POTIFY', 'claim': 'example', 'state': 'pending'}
        self.assertEqual(explain(pending), 'pending\nslot missing\ntransaction reference missing')
        self.assertEqual(explain({**pending, 'slot': 12}), 'pending\ntransaction reference missing')
        self.assertEqual(explain({**pending, 'reference': 'https://solscan.io/tx/example'}),
                         'pending\nslot missing')
