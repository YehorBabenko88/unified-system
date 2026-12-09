"""Run source checks with explicit dependencies and isolated interpreter flags.

This is a developer test launcher, not a protected runtime admission mechanism.
Only its child environment is normalized; global/user Git settings are untouched.
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import sysconfig
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--protocol', action='store_true', help='run the standalone async Consul protocol tests')
    parser.add_argument('--local', action='store_true', help='run explicitly inventoried local unit suites')
    args = parser.parse_args(argv)
    if args.protocol and args.local:parser.error('select one suite')
    dependencies = list(dict.fromkeys(sysconfig.get_paths()[key] for key in ('purelib', 'platlib')))
    environment = {
        key: value for key, value in os.environ.items()
        if not key.startswith('GIT_CONFIG_')
        and key not in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR',
                        'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES')
    }
    environment['PYTEST_DISABLE_PLUGIN_AUTOLOAD'] = '1'
    executable = str(Path(getattr(sys, '_base_executable', None) or sys.executable).resolve(strict=True))
    with tempfile.TemporaryDirectory(prefix='unified-source-checks-') as temporary:
        cache = str(Path(temporary) / 'import-cache')
        if args.protocol:
            body = "import pytest; raise SystemExit(pytest.main(['-p','pytest_asyncio.plugin','-q','-o','cache_dir=' + sys.argv[1], 'tests/test_consul_command_store.py']))"
        else:
            body = "import runpy; sys.argv=[sys.argv[0]]; runpy.run_path(sys.argv[0],run_name='__main__')"
        bootstrap = (
            'import sys; '
            f'sys.path[:0]={dependencies!r}; '
            f'sys.path.insert(0,{str(Path.cwd())!r}); '
            f'sys.argv={[str(ROOT / ("scripts/ci_local_units.py" if args.local else "scripts/ci_unittest.py")), temporary]!r}; '
            + body
        )
        return subprocess.run(
            [executable, '-I', '-S', '-B', '-X', 'pycache_prefix=' + cache, '-c', bootstrap],
            env=environment,
        ).returncode


if __name__ == '__main__':
    raise SystemExit(main())
