"""Regression for the finite signed Pell sampling and independent resolvents."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification" / "replay_pell_resolved_trace.py"


class ResolvedPellSamplingTest(unittest.TestCase):
    def test_covariance_and_different_time_resolutions(self):
        p = subprocess.run([sys.executable, "-O", str(REPLAY), "--indices", "5"],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        rows = [json.loads(line) for line in p.stdout.splitlines()]
        self.assertEqual(rows[0]["affine_discrete_Fourier_Sobolev_checks"], 60)
        self.assertEqual({row["case"] for row in rows[2:]},
                         {"bare", "nonzero_a", "a_vanishing_resolved", "post_Heisenberg_control"})
        for row in rows[2:]:
            self.assertLess(row["analytic_weighted_tail_upper"], 5e-14)
            self.assertLess(row["abs_full_Poisson_minus_direct"], 5e-12)
            self.assertLess(row["abs_clock_Poisson_minus_direct"], 5e-12)
