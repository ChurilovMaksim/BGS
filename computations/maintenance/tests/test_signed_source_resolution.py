"""Finite exact and numerical control anchors for signed trace resolution."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class SignedSourceResolutionTest(unittest.TestCase):
    def test_literal_small_fibres_and_order_sharp_tomography(self):
        script = ROOT / "computations" / "verification" / "replay_signed_source_resolution.py"
        proc = subprocess.run([sys.executable, "-B", "-O", str(script)],
                              capture_output=True, text=True, timeout=100, check=True)
        d = json.loads(proc.stdout)
        self.assertEqual(len(d["physical"]), 3)
        self.assertEqual(d["tomography"]["noncommuting_complete_tomography_cases"], 37)
        self.assertEqual(d["tomography"]["trigonometric_tests"], 75749)
        self.assertLess(d["tomography"]["largest_parseval_echo_overlap_discrepancy"], 1e-10)
        self.assertEqual(d["balanced_words"]["all_signed_words"], 3087)
        self.assertEqual(d["balanced_words"]["exhaustive_rounds"], 8)
