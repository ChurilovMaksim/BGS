"""Exact replay of the native hyperelliptic monodromy arithmetic."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_hyperelliptic_monodromy_contact_surface.py"
EXPECTED = ROOT / "evidence/research/native_hyperelliptic_monodromy_contact_surface_exclusion/expected.txt"

class HyperellipticMonodromyCertificate(unittest.TestCase):
    def test_default_and_optimized(self):
        raw = subprocess.check_output([sys.executable, "-B", str(REPLAY)])
        opt = subprocess.check_output([sys.executable, "-B", "-OO", str(REPLAY)])
        self.assertEqual(raw, opt)
        self.assertEqual(raw, EXPECTED.read_bytes())

if __name__ == "__main__":
    unittest.main()
