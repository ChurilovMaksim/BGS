"""Regression coverage for the December marked-return arithmetic, not its limits."""

from pathlib import Path
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[3]
VERIFICATION = ROOT / "computations" / "verification"


class DecemberMarkedReturnReplayTests(unittest.TestCase):
    def test_exact_grid_and_phase_replays(self):
        cases = (
            (
                "physical_same_time_low_weyl_mark_grid_replay_20261209.cjs",
                "Exact compatible-grid and charge cases: 3058.",
            ),
            (
                "physical_two_primitive_marks_geometry_replay_20261209.cjs",
                "Exact primitive two-mark grid, charge, and phase cases: 774.",
            ),
        )
        for filename, summary in cases:
            with self.subTest(replay=filename):
                run = subprocess.run(
                    ["node", str(VERIFICATION / filename)],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    timeout=20,
                    check=False,
                )
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual(run.stdout.strip(), summary)

    def test_pell_antipodal_arithmetic(self):
        run = subprocess.run(
            ["node", str(VERIFICATION / "physical_pell_antipodal_folded_phase_replay_20261209.cjs")],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        for key, count in (
            ("full_coset_shift_coefficients", 472),
            ("exact_positive_triangular_tapers", 360),
            ("near_resonance_modular_plaquettes", 44_448),
        ):
            with self.subTest(counter=key):
                self.assertRegex(run.stdout, rf"\b{key}: {count}\b")
