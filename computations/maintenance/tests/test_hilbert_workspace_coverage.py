"""Regression: the reviewed handoff entry points must actually execute in CI."""
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/maintenance'))
from verify_workspace import HILBERT_STANDALONE_CHECKS, is_root_python_check


class HilbertWorkspaceCoverage(unittest.TestCase):
    def test_all_new_first_wave_python_entries_discovered(self):
        registry=json.loads((ROOT/'record/claims.json').read_text())
        paths={rel for r in registry['claims']
               if r['id'].startswith('BGS-TRACE-') and 1864<=int(r['id'].rsplit('-',1)[-1])<=1973
               for rel in r['verifiers']}
        self.assertEqual(len(paths),147)
        root_checks={p.stem for p in (ROOT/'computations/verification').glob('*.py')
                     if is_root_python_check(p)}
        self.assertTrue(HILBERT_STANDALONE_CHECKS<=root_checks)
        for rel in paths:
            p=ROOT/rel
            self.assertTrue(p.is_file(),rel)
            self.assertEqual(p.parent,ROOT/'computations/verification')
            self.assertTrue(is_root_python_check(p),rel)


if __name__=='__main__':
    unittest.main()
