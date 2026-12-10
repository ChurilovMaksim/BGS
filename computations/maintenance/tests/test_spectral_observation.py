"""Exact controls for spectral height and unique observation of B3 targets."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification"


class SpectralObservationTest(unittest.TestCase):
    def replay(self, filename):
        p = subprocess.run([sys.executable, "-O", str(REPLAY / filename)],
                           capture_output=True, text=True, timeout=100, check=False)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_exact_finite_place_and_archimedean_controls(self):
        data = self.replay("spectral_height_replay.py")
        self.assertEqual(len(data["exact_disk"]), 5)
        self.assertEqual(len(data["exact_finite"]), 7)
        self.assertEqual(len(data["exact_complex_raw"]), 3)

    def test_unique_stars_with_competing_multisets(self):
        data = self.replay("replay_unique_intensity_readout.py")
        self.assertEqual(data["all_adjacent_pairs_reconstructed"], 150)
        self.assertEqual(data["anchored_cyclic_multisets_tested"], 26527)
        self.assertEqual(data["exact_solutions_all_predicted"], 22)
        self.assertEqual(data["noncongruent_B2_homometric_control_modulus"], 71)
