"""Finite dimension/window checks, not a proof of long-time dephasing."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


REPLAY = Path(__file__).resolve().parents[2] / "verification" / "marked_dephasing_20261210"


class MarkedDephasingTest(unittest.TestCase):
    def replay(self, filename):
        p = subprocess.run(
            [sys.executable, "-O", str(REPLAY/filename)],
            capture_output=True, text=True, timeout=100, check=False,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_exact_packing_and_actual_edges(self):
        out = self.replay("replay_marked_long_window_plateau.py")
        self.assertEqual(out["exact_gaussian_shift_cases"], 400)
        self.assertEqual(out["exact_harmonic_packing_rows"], 1170)
        self.assertEqual(len(out["physical_reduced_finite_edge_rows"]), 4)

    def test_synthetic_windows_and_bandlimited_sandwich(self):
        out = self.replay("replay_sparse_dephasing.py")
        self.assertEqual(out["separated_cases"], 12)
        self.assertEqual(out["sparse_cases"], 27)
        self.assertEqual(out["sandwich_cases"], 159)
        self.assertEqual(out["exact_spline_cases"], 241)
        self.assertEqual(out["signed_cases"], 6)

    def test_exact_discrete_signed_localization(self):
        p = subprocess.run(
            [sys.executable, "-O", str(REPLAY/"marked_signed_contact_replay.py")],
            capture_output=True, text=True, timeout=100, check=False,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("10842, 4884, 348, 3200, 220", p.stdout)
        self.assertIn("direct weighted windows=96, exact-period sharp replays=84", p.stdout)
