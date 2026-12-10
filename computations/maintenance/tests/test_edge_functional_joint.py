"""Finite exact functional dilation, periodic grid, and common pinch tests."""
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


class EdgeFunctionalJointTest(unittest.TestCase):
    def test_exact_dilation_and_periodic_grid(self):
        a = replay("edge_functional_calculus")
        b = replay("edge_period_two_rank")
        self.assertEqual(a["status"], "PASS")
        self.assertEqual(a["complete_record_count"], 16)
        self.assertEqual(a["Jackson_exact_mass_checks"], 104)
        self.assertEqual(b["status"], "PASS")
        self.assertEqual(b["dimension_affine_period_le_two_laws_at_literal_tau"], 8)

    def test_common_pinch(self):
        d = replay("common_quantum_pinching")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["exact_offset_distribution_controls"], 484)
        for row in d["finite_numerical_nested_pinch"]:
            self.assertLess(row["max_commutation_roundoff"], 1e-10)
            self.assertLess(row["common_pinch_max_op_bound_violation"], 1e-10)
