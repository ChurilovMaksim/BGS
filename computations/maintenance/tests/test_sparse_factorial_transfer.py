"""Run the exact sparse factorial transfer replay in scientific verification."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification" / "sparse_factorial_transfer_20261210.py"


class SparseFactorialTransferReplayTest(unittest.TestCase):
    def test_exact_replay(self):
        run = subprocess.run(
            [sys.executable, "-O", str(REPLAY)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report["cropped_power_cases"], 98_035)
        self.assertEqual(report["circle_cases"], 360)
        self.assertEqual(report["boundary_packet_cases"], 75)
