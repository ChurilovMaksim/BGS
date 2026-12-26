"""Finite exact rational replay of flat Fourier nonbacktracking cycles."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_unitary_nb_flat.py"
EXPECTED = ROOT / "evidence/research/native_unitary_weighted_nonbacktracking_cell_coefficients/expected.txt"

class NativeUnitaryNbFlat(unittest.TestCase):
    def test_default_and_optimized(self):
        raw = subprocess.check_output([sys.executable, "-B", str(REPLAY)])
        opt = subprocess.check_output([sys.executable, "-B", "-OO", str(REPLAY)])
        self.assertEqual(raw, opt)
        self.assertEqual(raw, EXPECTED.read_bytes())

if __name__ == "__main__":
    unittest.main()
