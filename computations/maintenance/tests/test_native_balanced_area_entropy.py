"""Finite exact replay of balanced cycle arithmetic and intrinsic thresholds."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_balanced_area_entropy.py"
EXPECTED = ROOT / "evidence/research/native_balanced_kernel_all_free_durations/expected.txt"

class NativeBalancedAreaEntropy(unittest.TestCase):
    def test_default_and_optimized(self):
        raw = subprocess.check_output([sys.executable, "-B", str(REPLAY)])
        opt = subprocess.check_output([sys.executable, "-B", "-OO", str(REPLAY)])
        self.assertEqual(raw, opt)
        self.assertEqual(raw, EXPECTED.read_bytes())

if __name__ == "__main__":
    unittest.main()
