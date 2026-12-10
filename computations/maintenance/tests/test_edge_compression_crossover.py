"""Finite exact Toeplitz endpoint counts and Wick-span checks."""
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class EdgeCompressionCrossoverTest(unittest.TestCase):
    def test_exact_finite_wick_counts(self):
        script = ROOT / "computations" / "verification" / "replay_edge_compression_crossover.py"
        proc = subprocess.run([sys.executable, "-B", "-O", str(script)],
                              capture_output=True, text=True, timeout=100, check=True)
        d = json.loads(proc.stdout)
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(sum(r["cyclic_words"] for r in d["finite_wick"]), 93518)
        for n, _cross, m4 in d["exact_unweighted_fourth"]:
            self.assertEqual(Fraction(m4), Fraction(8,3)+Fraction(1,3*n*n))
        self.assertEqual(d["continuum"]["exact_min_abs_constant"], "2/pi^2")
        self.assertLess(d["continuum"]["angular_fourth_residual"], 1e-8)
