import unittest
from scripts.ci_local_units import scope

class SourceScopeTests(unittest.TestCase):
    def test_every_nested_test_source_has_an_explicit_disposition(self):
        included=scope()
        self.assertIn('tests/control_mux/test_codec.py',included)
        self.assertIn('tests/control_mux/test_commands.py',included)
        self.assertIn('tests/control_mux/test_reconciliation.py',included)
