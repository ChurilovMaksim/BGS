"""Finite regression anchors for the stationary attainable trace heights."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


def replay(name):
    script = ROOT / "computations" / "verification" / f"replay_coherent_bragg_{name}.py"
    p = subprocess.run([sys.executable, "-E", str(script)],
                       capture_output=True, text=True, timeout=30, check=True)
    return json.loads(p.stdout)


class CoherentAttainmentTest(unittest.TestCase):
    def test_exact_resonant_phase_alignment(self):
        d = replay("attainment")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["nonergodic_exact"]["aligned_height"], "1/2")
        self.assertEqual(d["nonergodic_exact"]["exact_translated_block_and_gap_configurations"], 60)
        self.assertEqual(d["prescribed"]["actual_rotated_block_sums"], 9546)
        self.assertLess(d["simultaneous_ergodic"]["finite_guard_max_ratio"], 1)

    def test_arc_rearrangement_with_infinite_variance(self):
        d = replay("zero")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["finite_rearrangement"]["exhaustive_distinct_joint_placements"], 1632)
        self.assertEqual(d["infinite_variance_target"]["exact_enclosure_width_upper"], "4e-12")
        self.assertEqual(d["infinite_variance_target"]["mean"], "1")
        self.assertLess(d["prescribed"]["max_direct_discrepancy"], 1e-11)
