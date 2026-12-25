"""Finite reproducibility checks, not proofs of the asymptotic noisy law."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / 'computations/verification/replay_general_noisy_cat_arithmetic_scale.py'


class NoisyCatArithmeticScale(unittest.TestCase):
    def test_exact_replay_normal_and_optimized(self):
        normal = subprocess.check_output([sys.executable, '-B', str(REPLAY)], text=True, timeout=30)
        optimized = subprocess.check_output([sys.executable, '-B', '-OO', str(REPLAY)], text=True, timeout=30)
        self.assertEqual(normal, optimized)
        self.assertIn('m=19  N=87784138523761  exact period=19', normal)
        self.assertIn('det C mod p= 37', normal)
        self.assertIn('checked highest-digit p-cycles: 5040', normal)


if __name__ == '__main__':
    unittest.main()
