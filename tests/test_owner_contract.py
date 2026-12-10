"""The active source catalog follows the MASTER CLOSE46 ownership boundary."""
import unittest
from unified_system import module_catalog as catalog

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

    def test_research_and_backtesting_stay_with_math(self):
        caps = catalog.OWNER_CAPABILITIES
        for capability in ('strategy_execution', 'backtesting', 'strategy_training',
                           'research_result_sealing', 'paper_session_analytics'):
            self.assertIn(capability, caps['math'])
            self.assertNotIn(capability, caps['market_data'])
            self.assertNotIn(capability, caps['terminan'])
            self.assertNotIn(capability, caps['unified_system'])
        flattened = [cap for values in caps.values() for cap in values]
        self.assertEqual(len(flattened), len(set(flattened)))

    def test_complete_capability_map_is_exact_and_immutable(self):
        expected = {
            'unified_system': {'release_orchestration', 'module_compatibility', 'deployment_lifecycle'},
            'market_data': {'market_capture', 'footprint_storage', 'source_dataset_sealing'},
            'math': {'scientific_graph_execution', 'numerical_kernels', 'strategy_execution',
                     'backtesting', 'strategy_training', 'research_result_sealing',
                     'microstructure_analytics', 'paper_session_analytics'},
            'terminan': {'research_presentation', 'fleet_presentation'},
        }
        self.assertEqual(set(catalog.MODULE_IDS), set(expected))
        self.assertEqual({key: set(value) for key, value in catalog.OWNER_CAPABILITIES.items()}, expected)
        with self.assertRaises(TypeError):
            catalog.OWNER_CAPABILITIES['market_data'] = ('strategy_execution',)
