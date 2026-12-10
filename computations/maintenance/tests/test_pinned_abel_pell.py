"""Finite regressions for the fixed-kick Pell loss and Abel crossover."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[3]
REPLAYS = ROOT / "computations" / "verification" / "pinned_abel_20261210"
EVIDENCE = ROOT / "evidence" / "executions" / "20261210" / "pinned-abel-pell"


class PinnedPellAbelTest(unittest.TestCase):
    def replay(self, name, *args):
        p = subprocess.run(
            [sys.executable, "-O", str(REPLAYS / name), *args],
            cwd=ROOT, capture_output=True, text=True, timeout=60, check=False,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def test_exact_pinned_window(self):
        actual = self.replay("pinned_abel_loss_enclosure.py")
        self.assertEqual(actual, (EVIDENCE / "loss.jsonl").read_text())

    def test_independent_full_resolvent(self):
        data = json.loads(self.replay("abel_resolvent_comparison.py"))
        self.assertEqual(data["cases"], 144)

    def test_finite_crossover(self):
        text = self.replay("pinned_abel_crossover_replay.py", "--indices", "5", "7")
        rows = [json.loads(line) for line in text.splitlines()]
        self.assertEqual(len(rows), 6)
        for row in rows:
            self.assertGreaterEqual(row["scaled_Abel_off_clock"], -1e-10)
            self.assertAlmostEqual(
                row["scaled_Abel_clock"] + row["scaled_Abel_off_clock"],
                row["scaled_Abel_actual"],
            )
