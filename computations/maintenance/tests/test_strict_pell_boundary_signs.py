"""Exact strict-mask signs, including the original seven-dimensional fibre."""
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification" / "replay_pell_signed_boundary.py"


class StrictPellBoundarySignsTest(unittest.TestCase):
    def test_strict_mask_real_coupling_and_raw_aliases(self):
        p = subprocess.run([sys.executable, "-O", str(REPLAY)],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        d = json.loads(p.stdout)
        self.assertEqual(d["self_sha256"], hashlib.sha256(REPLAY.read_bytes()).hexdigest())
        self.assertEqual(d["physical_negative"], [3, 5, 9, 13, 15, 17, 21, 29, 37, 41])
        records = {row["r"]: row for row in d["rows"]}
        self.assertEqual(set(records), set(range(3, 46, 2)))
        self.assertEqual(records[3]["N"], "7")
        for r, row in records.items():
            lo, hi = map(Decimal, row["scaled_actual_contrast"])
            self.assertLess(lo, hi)
            if r in d["physical_negative"]:
                self.assertLess(hi, 0)
            else:
                self.assertGreater(lo, 0)
        self.assertGreater(Decimal(records[45]["scaled_actual_contrast"][0]), 380)
        self.assertLess(Decimal(records[45]["scaled_actual_linear_boundary"][1]), 77)

    def test_exact_algebraic_marked_return_jets(self):
        path = ROOT / "computations" / "verification" / "replay_marked_return_intensity_rigidity.py"
        p = subprocess.run([sys.executable, "-O", str(path)],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        d = json.loads(p.stdout)
        self.assertEqual(d["exact_word_denominators_verified"], 110)
        self.assertEqual(d["finite_native_word_jets"], 16)
        self.assertEqual(d["rational_shifts_verified"], 6105)
        for row in d["rows"]:
            q, _terms, lo, hi = row["q_nonzero_cosine_terms_jet_lower_upper_millionths"][0]
            self.assertEqual(q, 1)
            self.assertLess(lo, hi)
            self.assertLess(hi, 0)
