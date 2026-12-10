"""Finite beta-profile and origin-Fourier regressions."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification" / "replay_optimal_trace_revival_witness.py"


class OptimalTraceRevivalWitnessTest(unittest.TestCase):
    def test_exact_rational_and_finite_shift_controls(self):
        p = subprocess.run([sys.executable, "-O", str(REPLAY)],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        d = json.loads(p.stdout)
        self.assertEqual(d["exact_guards"]["bessel_1p8_lower"], "93021759/160000000")
        self.assertEqual(len(d["profiles"]), 5)
        self.assertEqual(len(d["finite_origin_controls"]), 5)
        for row in d["finite_origin_controls"]:
            self.assertAlmostEqual(row["actual_fourier"], row["expected_fourier"], places=5)
