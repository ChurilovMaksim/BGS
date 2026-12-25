"""The living manuscript date follows its registry, not the build clock."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'computations/maintenance'))
from render_manuscript_scope import snapshot


class ManuscriptScopeDate(unittest.TestCase):
    def test_snapshot_date_is_explicit_and_deterministic(self):
        rows = [{'id': 'BGS-TRACE-001', 'state': 'proved'}]
        self.assertIn(r'\newcommand{\BgsRegistryDate}{25 December 2026}',
                      snapshot(rows, '2026-12-25'))
        self.assertIn(r'\newcommand{\BgsRegistryDate}{1 January 2027}',
                      snapshot(rows, '2027-01-01'))
        with self.assertRaises(ValueError):
            snapshot(rows, '2026-13-25')


if __name__ == '__main__':
    unittest.main()
