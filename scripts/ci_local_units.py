"""Explicit self-contained source suites, separate from historical external stands."""
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]

def scope(root=ROOT):
    value=json.loads((root/'docs/ci/test-scope.json').read_bytes())
    included=value['local_unit_files']
    excluded=value['external_or_explicit_stand']
    actual=set()
    for path in (root/'tests').rglob('test*.py'):
        parents=path.relative_to(root/'tests').parts[:-1]
        if not parents:continue
        folder=root/'tests'
        discovered=True
        for part in parents:
            folder=folder/part
            if not (folder/'__init__.py').is_file():discovered=False
        if not discovered:actual.add(path.relative_to(root).as_posix())
    if len(set(included))!=len(included) or set(included)&set(excluded) or set(included)|set(excluded)!=actual:
        raise ValueError('UNCLASSIFIED_OR_DUPLICATED_TEST_SOURCE')
    return included

def main():
    files=scope()
    sys.path.insert(0,str(ROOT))
    sys.path[:0]=sorted({str((ROOT/name).parent) for name in files})
    import os
    os.environ['A4_COMPONENT_ROOT']=str(ROOT)
    suite=unittest.TestSuite()
    for name in files:
        selected=unittest.defaultTestLoader.loadTestsFromName(name[:-3].replace('/','.'))
        if not selected.countTestCases():raise ValueError('EMPTY_LOCAL_UNIT_FILE')
        suite.addTests(selected)
    outcome=unittest.TextTestRunner(verbosity=2).run(suite)
    print('EXTERNAL_OR_STAND_FILES_NOT_RUN='+str(len(json.loads((ROOT/'docs/ci/test-scope.json').read_bytes())['external_or_explicit_stand']))+'; see docs/ci/test-scope.json')
    return 0 if outcome.wasSuccessful() else 1

if __name__=='__main__':raise SystemExit(main())
