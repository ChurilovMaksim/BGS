"""Finite stable-relation, phase coupling and Toeplitz controls."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


def replay(name):
    script = ROOT / "computations" / "verification" / f"replay_{name}.py"
    p = subprocess.run([sys.executable, "-E", str(script)],
                       capture_output=True, text=True, timeout=30, check=True)
    return json.loads(p.stdout)


class JointStationaryTraceBodyTest(unittest.TestCase):
    def test_exact_origin_torus_and_sharp_pair(self):
        d = replay("coherent_joint_origin")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["orbit_grid"]["exact_character_alias_tests"], 3750)
        self.assertEqual(d["conditional_block_simulator"]["conditional_joining_character_tests"], 64)
        self.assertEqual(d["sharp_convex_body"]["exact_nonergodic_ratio_couplings"], 55)
        self.assertLess(d["pair_realization"]["max_direct_discrepancy"], 2e-10)

    def test_static_transport_and_missing_harmonic(self):
        d = replay("mixed_trace_transport")
        self.assertEqual(d["status"], "PASS")
        self.assertEqual(d["static_coupling"]["exact_conditional_kernel_equivariances"], 32768)
        self.assertEqual(d["toeplitz"]["exact_PSD_principal_minors"], 714)
        self.assertEqual(d["toeplitz"]["required_latent_first_moment"], "1")
        self.assertEqual(d["toeplitz"]["invalid_fill_principal_minor"], "-1")
