"""Exact coefficient replay and rational variance guards for the Galois obstruction."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_galois_cubic_exact.js"
EXPECTED = ROOT / "evidence/research/native_prime_power_galois_projective_nonisospectrality/expected.txt"


class NativeGaloisCubicExact(unittest.TestCase):
    def test_pinned_bigint_replay(self):
        raw = subprocess.check_output(["node", str(REPLAY)], timeout=30)
        self.assertEqual(raw, EXPECTED.read_bytes())


if __name__ == "__main__":
    unittest.main()
