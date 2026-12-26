"""Finite exact rational replay of critical hard-box color arithmetic."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_critical_hard_box_colors.py"
EXPECTED = ROOT / "evidence/research/native_critical_unmasked_hard_box_negative_all_orders/expected.txt"

class NativeCriticalHardBoxColors(unittest.TestCase):
    def test_default_and_optimized(self):
        raw = subprocess.check_output([sys.executable, "-B", str(REPLAY)])
        opt = subprocess.check_output([sys.executable, "-B", "-OO", str(REPLAY)])
        self.assertEqual(raw, opt)
        self.assertEqual(raw, EXPECTED.read_bytes())

if __name__ == "__main__":
    unittest.main()
