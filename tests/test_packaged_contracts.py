import importlib.resources
import unittest

class PackagedContractTests(unittest.TestCase):
    def test_control_mux_contract_resources_ship_inside_the_package(self):
        root=importlib.resources.files('unified_system.control_mux').joinpath('contracts')
        for name in ('control-mux-closed.schema.json','codec-bounds.json','operation-result-matrix.json','reconciliation-v3-review2.schema.json'):
            with self.subTest(name=name):self.assertTrue(root.joinpath(name).is_file())
