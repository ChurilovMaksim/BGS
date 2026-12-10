"""Audit the finite coherent-capacity controls and the optimization guard."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_coherent_bragg_capacity.py"
RECEIPT = ROOT / "evidence/executions/20261210/coherent-bragg-capacity/result.json"


class CoherentBraggCapacityTest(unittest.TestCase):
    def test_exact_controls_and_finite_numerics(self):
        p = subprocess.run([sys.executable, "-E", str(REPLAY)],
                           capture_output=True, text=True, timeout=30, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        obtained = json.loads(p.stdout)
        expected = json.loads(RECEIPT.read_text())
        for data in (expected, obtained):
            del data["elapsed_seconds"]
            finite = data["finite_measures"]
            self.assertLess(finite.pop("max_alias_roundoff"), 4e-15)
            self.assertLess(finite.pop("max_direct_vs_demodulated_difference"), 2e-11)
        new_rows = obtained["finite_measures"].pop("finite_size_rows")
        old_rows = expected["finite_measures"].pop("finite_size_rows")
        self.assertEqual(len(new_rows), len(old_rows))
        for new, old in zip(new_rows, old_rows):
            self.assertEqual(new["N"], old["N"])
            self.assertAlmostEqual(new["max_abs_amplitude_error"],
                                   old["max_abs_amplitude_error"], places=9)
        self.assertEqual(obtained, expected)
        self.assertEqual(obtained["exact_splitting"]["first_three_energy"], "61/64")
        self.assertEqual(obtained["exact_splitting"]["full_energy"], "1")

    def test_optimization_cannot_disable_assertions(self):
        p = subprocess.run([sys.executable, "-O", str(REPLAY)],
                           capture_output=True, text=True, timeout=30, check=False)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Verification requires assertions", p.stderr)
