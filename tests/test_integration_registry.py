import copy,hashlib,json,shutil,tempfile
from pathlib import Path
import unittest
from unified_system.integration_registry import RegistryRejected,decode,verify_identity,verify_ownership

ROOT=Path(__file__).resolve().parents[1]/'coordination'

def synthetic_ownership(value):
    value = copy.deepcopy(value)
    # The archived six-repository allocations are evidence, not current inputs.
    for agent in value['agents']:
        agent.pop('additional_allocations', None)
    return value


def write_json(path, value):
    path.write_text(json.dumps(value, sort_keys=True), encoding='utf-8')


def synthetic_registry(target):
    for source in ROOT.glob('*.json'):
        shutil.copyfile(source, target / source.name)
    owners = synthetic_ownership(json.loads((target / 'ownership.v1.json').read_bytes()))
    write_json(target / 'ownership.v1.json', owners)
    manifest = json.loads((target / 'integration-manifest.v1.json').read_bytes())
    manifest['modules'] = {key: value for key, value in manifest['modules'].items()
                           if key not in ('strattester', 'meta_analyse')}
    manifest['ownership_sha256'] = hashlib.sha256((target / 'ownership.v1.json').read_bytes()).hexdigest()
    write_json(target / 'integration-manifest.v1.json', manifest)


def synthetic_acceptance(target):
    source = ROOT.parent / 'acceptance/20261106'
    shutil.copytree(source, target)
    release = json.loads((target / 'release-manifest.json').read_bytes())
    baseline = json.loads((target / 'integration-baseline.json').read_bytes())
    modules = {key: value for key, value in baseline['modules'].items()
               if key not in ('strattester', 'meta_analyse')}
    baseline['modules'] = modules
    release['source_modules'] = modules
    write_json(target / 'integration-baseline.json', baseline)
    owners = synthetic_ownership(json.loads((target / 'ownership-registry.json').read_bytes()))
    write_json(target / 'ownership-registry.json', owners)
    release['coordination_manifest_sha256'] = hashlib.sha256((target / 'integration-baseline.json').read_bytes()).hexdigest()
    release['ownership_sha256'] = hashlib.sha256((target / 'ownership-registry.json').read_bytes()).hexdigest()
    write_json(target / 'release-manifest.json', release)
    index = json.loads((target / 'package-index.json').read_bytes())
    for name in index['files']:
        index['files'][name] = hashlib.sha256((target / name).read_bytes()).hexdigest()
    write_json(target / 'package-index.json', index)


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);synthetic_registry(self.root)
        self.manifest=json.loads((self.root/'integration-manifest.v1.json').read_text(encoding='utf-8'))
        self.pin=hashlib.sha256((self.root/'integration-manifest.v1.json').read_bytes()).hexdigest()
        self.candidate={'schema':'unified.integration-candidate.v1','mode':'LAB_SIMULATION','contracts_sha256':self.manifest['contracts_sha256'],'modules':{k:{p:v[p] for p in ('head','tree')}for k,v in self.manifest['modules'].items()}}
    def test_matching_identity_never_authorizes_runtime_or_trading(self):
        actual=verify_identity(self.root,self.candidate,expected_manifest_sha256=self.pin)
        self.assertEqual(actual['runtime_admission'],'BLOCKED');self.assertFalse(actual['deployment_authorized']);self.assertFalse(actual['trading_authorized'])
    def test_mixed_missing_extra_head_tree_and_contract_versions_rejected(self):
        variants=[]
        for field in ('head','tree'):
            value=copy.deepcopy(self.candidate);value['modules']['math'][field]='0'*40;variants.append(value)
        value=copy.deepcopy(self.candidate);del value['modules']['math'];variants.append(value)
        value=copy.deepcopy(self.candidate);value['modules']['ADMINIT']={'head':'0'*40,'tree':'0'*40};variants.append(value)
        value=copy.deepcopy(self.candidate);value['contracts_sha256']='0'*64;variants.append(value)
        for value in variants:
            with self.subTest(value=value),self.assertRaises(RegistryRejected):verify_identity(self.root,value,expected_manifest_sha256=self.pin)
    def test_external_manifest_pin_cannot_be_replaced_by_candidate_claim(self):
        with self.assertRaises(RegistryRejected):verify_identity(self.root,self.candidate,expected_manifest_sha256='0'*64)
        self.candidate['approved']=True
        with self.assertRaises(RegistryRejected):verify_identity(self.root,self.candidate,expected_manifest_sha256=self.pin)
    def test_real_trading_and_json_duplicate_claims_denied(self):
        self.candidate['mode']='LIVE'
        with self.assertRaises(RegistryRejected):verify_identity(self.root,self.candidate,expected_manifest_sha256=self.pin)
        for raw in (b'{"approved":false,"approved":true}',b'{"revision":NaN}'):
            with self.assertRaises(RegistryRejected):decode(raw)
    def test_eight_scopes_isolated_and_conflicting_reservations_denied(self):
        owners=json.loads((self.root/'ownership.v1.json').read_text(encoding='utf-8'));self.assertTrue(verify_ownership(owners))
        owners['agents'][1]['allowed_files'].append(owners['agents'][0]['allowed_files'][0])
        with self.assertRaises(RegistryRejected):verify_ownership(owners)
    def test_shared_worktree_denied(self):
        owners=json.loads((self.root/'ownership.v1.json').read_text(encoding='utf-8'));owners['agents'][4]['worktree']=owners['agents'][0]['worktree']
        with self.assertRaises(RegistryRejected):verify_ownership(owners)
    def test_agent_cannot_reserve_common_contract_or_activation_files(self):
        owners=json.loads((self.root/'ownership.v1.json').read_text(encoding='utf-8'))
        owners['agents'][4]['allowed_files'].append('unified_system/service_bootstrap.py')
        with self.assertRaises(RegistryRejected):verify_ownership(owners)
    def test_rehashed_candidate_cannot_hide_changed_contract_or_gate_bytes(self):
        with tempfile.TemporaryDirectory(prefix='registry-test-owned-') as temporary:
            target=Path(temporary)
            for source in self.root.glob('*.json'):shutil.copyfile(source,target/source.name)
            (target/'mandatory-gates.v1.json').write_text('{"go":"GO"}')
            with self.assertRaises(RegistryRejected):verify_identity(target,self.candidate,expected_manifest_sha256=self.pin)
    def test_windows_path_aliases_and_case_collisions_rejected(self):
        for path in ('UNIFIED_SYSTEM/LAN_TRANSPORT.PY','unified_system/../unified_system/contracts.py','unified_system\\contracts.py'):
            owners=json.loads((self.root/'ownership.v1.json').read_text(encoding='utf-8'))
            owners['agents'][1]['allowed_files'].append(path)
            with self.subTest(path=path),self.assertRaises(RegistryRejected):verify_ownership(owners)
    def test_unsafe_repository_path_spelling_rejected(self):
        for path in ('/unified_system/x.py','C:/x.py','unified_system//x.py','./unified_system/x.py','unified_system/x.py.','unified_system/CON.py','unified_system/x.py:stream'):
            owners=json.loads((self.root/'ownership.v1.json').read_text(encoding='utf-8'));owners['agents'][1]['allowed_files'].append(path)
            with self.subTest(path=path),self.assertRaises(RegistryRejected):verify_ownership(owners)

class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.package=Path(self.temp.name)/'synthetic-package';synthetic_acceptance(self.package)

    def test_package_integrity_never_grants_execution(self):
        from unified_system.integration_registry import verify_acceptance_package
        package=self.package
        pin=hashlib.sha256((package/'package-index.json').read_bytes()).hexdigest()
        result=verify_acceptance_package(package,expected_index_sha256=pin)
        self.assertFalse(result['physical_authorized']);self.assertEqual(result['go'],'NO-GO')
    def test_modified_member_and_wrong_external_pin_rejected(self):
        from unified_system.integration_registry import verify_acceptance_package
        source=self.package
        pin=hashlib.sha256((source/'package-index.json').read_bytes()).hexdigest()
        with self.assertRaises(RegistryRejected):verify_acceptance_package(source,expected_index_sha256='0'*64)
        with tempfile.TemporaryDirectory(prefix='acceptance-owned-test-') as temporary:
            target=Path(temporary)/'package';shutil.copytree(source,target)
            (target/'rollback-plan.md').write_bytes(b'changed')
            with self.assertRaises(RegistryRejected):verify_acceptance_package(target,expected_index_sha256=pin)
    def test_additional_allocation_cannot_claim_another_scope(self):
        owners=json.loads((self.package/'ownership-registry.json').read_bytes())
        duplicate=dict(owners['agents'][0]);duplicate['branch']='test-unique';duplicate['worktree']='C:/test-owned-unique'
        owners['agents'][6]['additional_allocations']=[duplicate]
        with self.assertRaises(RegistryRejected):verify_ownership(owners)


class HistoricalRegistryRejectionTests(unittest.TestCase):
    def test_six_owner_evidence_is_not_a_current_ownership_registry(self):
        value=json.loads((ROOT/'ownership.v1.json').read_bytes())
        with self.assertRaises(RegistryRejected):verify_ownership(value)

    def test_six_owner_acceptance_is_not_current_admission(self):
        from unified_system.integration_registry import verify_acceptance_package
        package=ROOT.parent/'acceptance/20261106'
        pin=hashlib.sha256((package/'package-index.json').read_bytes()).hexdigest()
        with self.assertRaises(RegistryRejected):verify_acceptance_package(package,expected_index_sha256=pin)

if __name__=='__main__':unittest.main()
