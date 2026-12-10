"""Finite exact normalizations for toral discount covariance and cumulants."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


def replay(name, optimized=True):
    script = ROOT / "computations" / "verification" / f"replay_{name}.py"
    flags = ["-B", "-O"] if optimized else ["-B", "-E"]
    p = subprocess.run([sys.executable, *flags, str(script)],
                       capture_output=True, text=True, timeout=30, check=True)
    return json.loads(p.stdout)


class ToralDiscountRationalityTest(unittest.TestCase):
    def test_exact_bare_cosine_constant_and_cubic_poles(self):
        a = replay("edge_closed_covariance")
        b = replay("toral_all_degree_cubic")
        self.assertEqual(a["cutovers_checked"], [15, 18])
        self.assertEqual(a["bare_cos_coefficient_over_pi4"],
                         ["4474105615829004203/4096000000000000",
                          "-373437185255489917/512000000000000"])
        self.assertEqual(b["leading_real_pole"], "11/32")
        self.assertEqual(b["after_cancelling_at_i"], "27i/64")

    def test_exact_connected_cumulants_and_polyspectra(self):
        a = replay("toral_connected_cumulants", False)
        self.assertEqual(a["status"], "PASS")
        self.assertEqual(a["direct"]["direct_toral_primitive_product_cumulants"], 1864)
        self.assertEqual(a["direct"]["exact_complex_bispectrum_comparisons"], 32)
        self.assertEqual(a["cycles"]["exact_cycle_DAG_states"], 9345)
        self.assertEqual(a["maximal_graphs"]["all_ordered_degree_lists_through_10"], 1013)
