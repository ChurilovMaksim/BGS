"""Finite skewness/winding and synthetic phase Dirichlet form regressions."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


def replay(name):
    script = ROOT / "computations" / "verification" / f"replay_{name}.py"
    p = subprocess.run([sys.executable, "-B", "-O", str(script)],
                       capture_output=True, text=True, timeout=100, check=True)
    return json.loads(p.stdout)


class EdgeLocalLimitAndDirichletTest(unittest.TestCase):
    def test_exact_native_skewness_and_integer_winding(self):
        d = replay("edge_local_limit_skew")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["winding_determinant"], -4)
        self.assertEqual(d["native_frequency_lattice_hits"], 426)
        self.assertEqual(d["bare_smooth_force_T_ge_2_integer_affine"], [124257120, -53601120])
        self.assertEqual(d["zero_coupling_third_cumulant_over_pi_cubed"], "776607/400000000")

    def test_finite_commutator_lag_and_angular_checks(self):
        d = replay("edge_phase_dirichlet")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["exact_time_covariance_cases"], 1024)
        self.assertEqual(d["complex_angular_polynomials"], 25)
        self.assertLess(float(d["max_mixed_grid_error"]), 1e-8)
