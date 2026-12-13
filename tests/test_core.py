import unittest
from invoice_reference_revision_conflict import run
fixture = {'rows': [{'id': 'x', 'revision': 1, 'currency': 'EUR', 'minor_units': 1}, {'id': 'x', 'revision': 1, 'currency': 'EUR', 'minor_units': 2}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'conflicts': [{'id': 'x', 'revision': 1, 'variants': [['EUR', 1], ['EUR', 2]]}]})
    def test_boundary(self):
        self.assertEqual(run({'rows': []}), {'conflicts': []})
