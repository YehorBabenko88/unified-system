"""The active source catalog follows the ownership accepted on main."""
import unittest
from unified_system import module_catalog as catalog
from unified_system.release_manifest import validate_manifest

class OwnerContractTests(unittest.TestCase):
    def test_exact_repository_roster_is_immutable(self):
        expected = {
            'market_data': 'YehorBabenko88/bybit-cluster-grid',
            'math': 'YehorBabenko88/math',
            'terminan': 'YehorBabenko88/Terminan',
            'unified_system': 'YehorBabenko88/unified-system',
        }
        self.assertEqual(dict(catalog.OWNER_REPOSITORIES), expected)
        with self.assertRaises(TypeError):
            catalog.OWNER_REPOSITORIES['market_data'] = 'retired/owner'

    def test_research_and_backtesting_stay_with_grid(self):
        caps = catalog.OWNER_CAPABILITIES
        for capability in ('strategy_execution', 'backtesting', 'strategy_training', 'research_result_sealing'):
            self.assertIn(capability, caps['market_data'])
            self.assertNotIn(capability, caps['math'])
            self.assertNotIn(capability, caps['terminan'])
        self.assertIn('paper_session_analytics', caps['terminan'])
        flattened = [cap for values in caps.values() for cap in values]
        self.assertEqual(len(flattened), len(set(flattened)))
