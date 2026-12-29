"""Registry-constrained recovery sources must execute in the hosted workspace runner."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'computations/maintenance'))
from verify_workspace import is_root_python_check

class RecoveryDispatch(unittest.TestCase):
    def test_all_recovered_checks_are_registered_and_discoverable(self):
        claims = json.loads((ROOT / 'record/claims.json').read_text())['claims']
        rows = {r['id']: r for r in claims}
        expected_sizes = {'BGS-TRACE-2132': 5, 'BGS-TRACE-2133': 6, 'BGS-TRACE-2134': 2}
        sources = set()
        for claim, size in expected_sizes.items():
            checks = rows[claim]['verifiers']
            self.assertEqual(len(checks), size, claim)
            for path in checks:
                p = ROOT / path
                self.assertEqual(p.parent, ROOT / 'computations/verification')
                self.assertTrue(p.is_file(), path)
                self.assertTrue(is_root_python_check(p), path)
            sources.update(checks)
        self.assertEqual(len(sources), 13)

if __name__ == '__main__':
    unittest.main()
