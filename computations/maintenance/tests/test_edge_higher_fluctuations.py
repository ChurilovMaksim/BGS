"""Finite exact native cumulants and scalar rational quantile constants."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
RECEIPTS = ROOT / "evidence" / "executions" / "20261210" / "physical-edge-higher-fluctuations"


def replay(name):
    script = ROOT / "computations" / "verification" / f"replay_{name}.py"
    p = subprocess.run([sys.executable, "-B", "-O", str(script)],
                       capture_output=True, text=True, timeout=100, check=True)
    return json.loads(p.stdout)


class EdgeHigherFluctuationTest(unittest.TestCase):
    def test_exact_native_higher_cumulants(self):
        d = replay("edge_cumulant_hierarchy")
        self.assertEqual(d, json.loads((RECEIPTS / "hierarchy.json").read_text()))
        self.assertEqual([d["physical"][str(j)]["sign"] for j in range(3, 7)],
                         ["positive", "negative", "positive", "positive"])
        self.assertEqual(d["orders"]["6"]["enumerated_sorted_rows"], 1125)

    def test_median_and_half_rank_constants(self):
        d = replay("edge_scalar_quantile")
        self.assertEqual(d, json.loads((RECEIPTS / "quantile.json").read_text()))
        self.assertEqual(d["bare_median_displacement_over_pi"], "-258869/15982935000")
