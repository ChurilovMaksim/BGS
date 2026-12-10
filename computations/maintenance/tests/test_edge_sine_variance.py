"""Exact native Fourier and pressure-margin replay for the imaginary edge."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class EdgeSineVarianceTest(unittest.TestCase):
    def test_literal_rational_enclosure(self):
        script = ROOT / "computations" / "verification" / "replay_edge_sine_variance.py"
        proc = subprocess.run([sys.executable, "-B", "-O", str(script)],
                              capture_output=True, text=True, timeout=30, check=True)
        record = ROOT / "evidence" / "executions" / "20261210" / "physical-edge-sine-variance" / "result.json"
        d = json.loads(proc.stdout)
        self.assertEqual(d, json.loads(record.read_text()))
        self.assertEqual(d["variance_over_pi_squared"], "3196587/160000")
        self.assertEqual(d["nonzero_force_lags"], [])
        self.assertEqual(d["absolute_literal_error_lt"], "1.3e-34")
