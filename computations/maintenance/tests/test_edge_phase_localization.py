"""Finite exact subgroup counts and independent phase-window controls."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class EdgePhaseLocalizationTest(unittest.TestCase):
    def test_strict_phase_endpoint_and_dirichlet_controls(self):
        script = ROOT / "computations" / "verification" / "replay_edge_phase_localization.py"
        proc = subprocess.run([sys.executable, "-B", "-O", str(script)],
                              capture_output=True, text=True, timeout=100, check=True)
        d = json.loads(proc.stdout)
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["phase"]["exact_root_subgroup_tests"], 126)
        self.assertEqual(d["phase"]["endpoint_tests"], 60)
        self.assertEqual(d["phase"]["critical_color_fraction"], "2/3 (global 1/2)")
        self.assertLess(d["boundary"]["independent_grid_fourier_residual"], 1e-40)
