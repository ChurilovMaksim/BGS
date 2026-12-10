"""Finite checks for the literal normalized coherent mark comparison."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


VERIFY = Path(__file__).resolve().parents[2] / "verification"
SCRIPTS = VERIFY / "marked_energy_20261210"


class CoherentMarkedEnergyTest(unittest.TestCase):
    def replay(self, filename, *args):
        p = subprocess.run(
            [sys.executable, "-O", str(SCRIPTS / filename), *map(str,args)],
            capture_output=True, text=True, timeout=100, check=False,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_signed_sibling_certificates(self):
        data = self.replay("replay_marked_sibling_109.py", "--verification-dir", VERIFY)
        rows = data["rows"]
        self.assertEqual([x["normalized_signed_marked_score"] for x in rows],
                         ["60287/50", "-491/20000", "26239/10000"])
        self.assertEqual([x["bound_type"] for x in rows],
                         ["strict_lower", "strict_upper", "strict_lower"])

    def test_early_edge_weyl_geometry(self):
        data = self.replay("replay_primitive_edge_operator_tail.py")
        self.assertEqual(len(data["cases"]), 15)

    def test_actual_small_matrix_words(self):
        data = self.replay("replay_marked_energy_finite_all_time.py")
        self.assertEqual(data["normalized_root_energy_error_bound"], "0.00067*sqrt(B)")
        self.assertEqual(len(data["finite_trace_rows"]), 16)
        self.assertEqual(sum(r["tau"]=="1e-80" for r in data["finite_trace_rows"]), 8)
