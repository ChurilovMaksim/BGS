"""Finite exact Pell plateaus and dense varying-coupling diagnostics."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


REPLAY = Path(__file__).resolve().parents[2] / "verification" / "pell_palm_20261210"


class PellPalmPlateauTest(unittest.TestCase):
    def run_rows(self, *args):
        p = subprocess.run(
            [sys.executable, "-O", str(REPLAY/"pell_palm_replay.py"), *args],
            capture_output=True, text=True, timeout=100, check=False,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return [json.loads(line) for line in p.stdout.splitlines()]

    def test_exact_physical_rank_and_counts(self):
        row, = self.run_rows("--indices")
        self.assertEqual(row["r"], 105)
        self.assertEqual(row["physical_hit_probability_upper"], "139/N")
        self.assertEqual(row["k1_large_gaps"], 105)
        self.assertEqual(len(row["exact_rank_classes_ranks_multiplicities"]), 8)
        self.assertEqual(sum(m for _,m in row["exact_rank_classes_ranks_multiplicities"]), 105)
        self.assertEqual(row["distinct_ordered_close_pairs"],
                         "574969265620033037922004182268395934075941192986320925646683998848949386546960")

    def test_dense_varying_profiles(self):
        rows = self.run_rows("--indices", "5", "7")
        self.assertEqual(len(rows), 7)
        dense = [row for row in rows if "Palm_mean_and_second" in row]
        self.assertEqual(len(dense), 4)
        self.assertEqual({row["N"] for row in dense}, {41,239})
