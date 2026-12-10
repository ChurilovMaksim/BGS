"""Exact controls for first-window arithmetic and universal finite observation."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification"


class ExactSpectralRecoveryTest(unittest.TestCase):
    def replay(self, path):
        p = subprocess.run([sys.executable, "-O", str(REPLAY / path)],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def test_degree_packing(self):
        data = json.loads(self.replay("replay_heisenberg_degree_separation.py"))
        self.assertEqual(len(data["rows"]), 13)
        self.assertEqual(data["distinct_weighted_degrees"], 2125)

    def test_exact_intensity_and_trace_controls(self):
        out = self.replay("replay_form_factor_freedom.py")
        self.assertIn("(255, 98, 350, 800)", out)
        self.assertIn("(105, 612, 952)", out)
        self.assertIn("Groebner/Bezout fibers: 20", out)
