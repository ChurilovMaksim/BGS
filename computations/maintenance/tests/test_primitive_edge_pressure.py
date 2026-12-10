"""Finite exact arithmetic regressions for the fixed edge and its linear response."""

from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import unittest


REPLAY = Path(__file__).resolve().parents[2] / "verification" / "primitive_edge_20261210"


class PrimitiveEdgePressureTest(unittest.TestCase):
    def run_replay(self, name):
        run = subprocess.run(
            [sys.executable, "-O", str(REPLAY / name)], capture_output=True,
            text=True, timeout=30, check=False,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_exact_normalization(self):
        row = self.run_replay("replay_primitive_edge_normalization.py")
        self.assertEqual(row["exact_V_over_pi_squared"], ["7/500000", "29967903/2000000"])
        self.assertEqual(row["nonzero_ordinary_modes"], 32)
        self.assertEqual(row["forward_intersections"], 2)

    def test_pressure_tail_and_entropy_remainder(self):
        row = self.run_replay("replay_primitive_edge_pressure_roughness.py")
        self.assertEqual(row["exact_two_tail_polynomial_identities"], 1860)
        self.assertEqual(Fraction(row["pressure_over_pi_squared"]) / 2,
                         Fraction(7834656061, 8000000))
        ratio = Fraction(1, 10**61)
        normalized_tail = Fraction(24, 100) * ratio**3 * 10**160 / (1 - ratio)
        self.assertLess(normalized_tail, Fraction(3, 10**24))

    def test_actual_fixed_point_budget(self):
        row = self.run_replay("replay_literal_primitive_edge_holder.py")
        self.assertEqual(row["exact_hessian_b_over_pi_sq"], ["-19606/125", "24306/125"])
        self.assertEqual(row["literal_exponent_deficit_over_tau_certified"], ["98", "100"])
        self.assertEqual(row["signed_prefix_terms"], 40000)
