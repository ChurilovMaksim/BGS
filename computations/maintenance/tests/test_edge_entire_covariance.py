"""Reproduce the exact orbit grouping and independent direct-lag anchors."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
RECEIPTS = ROOT / "evidence" / "executions" / "20261210" / "physical-edge-entire-covariance"


class EdgeEntireCovarianceTest(unittest.TestCase):
    def test_exact_orbit_and_direct_lag_replays(self):
        for name, receipt in (("entire_covariance", "entire"), ("direct_phase_covariance", "direct")):
            with self.subTest(name=name):
                script = ROOT / "computations" / "verification" / f"replay_edge_{name}.py"
                p = subprocess.run([sys.executable, "-B", "-O", str(script)],
                                   capture_output=True, text=True, timeout=100, check=True)
                observed = json.loads(p.stdout)
                expected = json.loads((RECEIPTS / (receipt+".json")).read_text())
                for d in (observed, expected):
                    d.pop("elapsed_seconds", None)
                self.assertEqual(observed, expected)
                self.assertEqual(observed["status"], "PASS")
