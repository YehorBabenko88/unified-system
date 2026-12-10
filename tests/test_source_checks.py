"""Exercise the test launcher in a fresh process with hostile ambient Git config."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/source_checks.py'

class SourceCheckLauncherTests(unittest.TestCase):
    def test_child_is_isolated_and_ambient_git_config_is_removed(self):
        with tempfile.TemporaryDirectory() as tmp:
            tests = Path(tmp) / 'tests'
            tests.mkdir()
            (tests / 'test_probe.py').write_text("import os,sys,unittest\nfrom pathlib import Path\nclass Probe(unittest.TestCase):\n def test_flags(self):\n  self.assertTrue(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)\n  self.assertIsNotNone(sys.pycache_prefix)\n  self.assertEqual(Path(sys.executable),Path(sys.executable).resolve())\n  self.assertNotIn('GIT_CONFIG_COUNT',os.environ)\n")
            env = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='invalid.key')
            env.pop('GIT_CONFIG_VALUE_0', None)
            result = subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp, env=env, capture_output=True, text=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('Ran 1 test', result.stderr)

    def test_failing_child_keeps_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            tests = Path(tmp) / 'tests'
            tests.mkdir()
            (tests / 'test_probe.py').write_text("import unittest\nclass Probe(unittest.TestCase):\n def test_failure(self):self.fail('expected negative fixture')\n")
            result = subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp, capture_output=True, text=True, timeout=20)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('FAILED', result.stderr)
