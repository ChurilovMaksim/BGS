"""Exact full-window sign guards and deterministic original-mask enclosure."""
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification"
EVIDENCE = ROOT / "evidence" / "executions" / "20261210" / "pell-susceptibility"


class PellMarkedResponseTest(unittest.TestCase):
    def replay(self, suffix, *args):
        path = REPLAY / ("replay_pell_" + suffix + ".py")
        p = subprocess.run([sys.executable, "-O", str(path), *args],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.loads(p.stdout)
        self.assertEqual(data["self_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
        return data

    def test_strict_mask_sign_and_guards(self):
        data = self.replay("signed_full_band_edge_response")
        rows = {r["r"]: r for r in data["rows"]}
        self.assertEqual(set(rows), set(range(23, 106, 2)))
        self.assertEqual(data["literal_full_signed_positive_intervals"], list(range(47, 106, 2)))
        self.assertEqual(data["exact_K_over_pi2_sqrt2"], "29967903/4000000")
        self.assertLess(rows[47]["selection_rule_scaled_off_upper"], 9)
        self.assertLess(max(rows[r]["selection_rule_scaled_off_upper"] for r in range(49, 106, 2)), 1)
        self.assertLess(rows[83]["full_scaled_coefficient_error_upper"], 8e-15)

    def test_original_mask_interval(self):
        data = self.replay("original_mask_gevrey")
        self.assertEqual(data, json.loads((EVIDENCE / "original_mask_gevrey.json").read_text()))
        lo, hi = map(Decimal, data["r83_physical_interval_with_rational_guards"])
        self.assertGreaterEqual(lo, Decimal("231.5362279686403572"))
        self.assertLessEqual(hi, Decimal("231.5362279686403733"))
        self.assertLess(lo, hi)
