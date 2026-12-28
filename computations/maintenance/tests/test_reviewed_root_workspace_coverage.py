"""Regression for bounded reviewed top-level root entrypoints omitted by main-sentinel discovery."""
import json
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/maintenance'))
from verify_workspace import REVIEWED_ROOT_STANDALONE_CHECKS, is_root_python_check

class ReviewedRootCoverage(unittest.TestCase):
    def test_exact_reviewed_linked_entries_are_discovered(self):
        expected = {'native_all_rank_tail_transfer_exact', 'native_all_vertical_midpoint_exact',
                    'native_caustic_echo_arithmetic_exact','native_far_generic_green_exact',
                    'native_fine_block_residue_exact','native_four_cycle_spline_cutoff_exact',
                    'native_near_block_noise_kinetic_exact','native_principal_caustic_slopes_exact',
                    'native_uncharged_full_cue_limit','native_uncharged_hall_littlewood_exact',
                    'native_vertical_caustic_fejer_exact','verify_native_green_optimal_lie'}
        self.assertTrue(expected <= REVIEWED_ROOT_STANDALONE_CHECKS)
        registry=json.loads((ROOT/'record/claims.json').read_text())
        linked={rel for row in registry['claims'] for rel in row['verifiers']}
        for name in expected:
            rel = 'computations/verification/'+name+'.py'
            p=ROOT/rel
            self.assertTrue(p.is_file(),rel)
            self.assertIn(rel,linked)
            self.assertTrue(is_root_python_check(p),rel)

if __name__=='__main__': unittest.main()
