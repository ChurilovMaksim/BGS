"""Exact swapped-energy Poisson bracket certificate controls."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_swapped_bracket_two_step_trace.py"
EXPECTED = ROOT / "evidence/research/native_swapped_bracket_separation_uniform_two_step_phase_trace_and_inverse_radius/expected.json"

class NativeSwappedBracketCertificate(unittest.TestCase):
    def test_exact_default_and_optimized_replay(self):
        normal = subprocess.check_output([sys.executable, "-B", str(REPLAY)])
        optimized = subprocess.check_output([sys.executable, "-B", "-OO", str(REPLAY)])
        self.assertEqual(normal, optimized)
        self.assertEqual(normal, EXPECTED.with_name("expected_stdout.txt").read_bytes())
        result = json.loads(EXPECTED.read_bytes())
        text = normal.decode("ascii")
        for row in result["fibers"]:
            self.assertIn("R "+row["R_sha256"], text)
            self.assertIn("H "+row["H_sha256"], text)
            self.assertIn("BM "+row["BM_sha256"], text)
        self.assertEqual([x["Hankel"] for x in result["fibers"]], [143, 274])
        self.assertEqual(result["negative_swapped_gcd"], [1])

if __name__ == "__main__":
    unittest.main()
