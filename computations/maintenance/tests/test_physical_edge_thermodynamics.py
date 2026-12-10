"""Finite cyclotomic frame and physical periodic guard regression."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


def replay(name):
    script = ROOT / "computations" / "verification" / f"replay_edge_{name}.py"
    p = subprocess.run([sys.executable, "-B", "-O", str(script)],
                       capture_output=True, text=True, timeout=30, check=True)
    return json.loads(p.stdout)


class PhysicalEdgeThermodynamicsTest(unittest.TestCase):
    def test_exact_finite_coherent_frame(self):
        d = replay("tight_frame")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(sum(r["exact_frame_mode_entries"] for r in d["frame"]), 6630)
        self.assertEqual([r["N"] for r in d["frame"]], [3, 5, 7, 9, 11, 15])

    def test_literal_periodic_rank_certificate(self):
        d = replay("joint_periodic_witness")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["exact_bare_coefficients"], ["153/25", "-7/250"])
        self.assertEqual(d["normalized_periodic_determinant_floor"], 1799)
        self.assertEqual(d["cosine_cycle_mean_upper"], -74)
