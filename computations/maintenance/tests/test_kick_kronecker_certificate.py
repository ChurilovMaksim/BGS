"""Finite witness coverage and a separately assembled exact modular replay."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations" / "verification" / "kick_kronecker_20261210"
EVIDENCE = ROOT / "evidence" / "executions" / "20261210" / "kick-kronecker"


class KickKroneckerCertificateTest(unittest.TestCase):
    def replay(self, filename, *args):
        p = subprocess.run(
            [sys.executable, "-O", str(REPLAY/filename), *map(str,args)],
            capture_output=True, text=True, timeout=100, check=False,
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def test_table_scope_and_small_independent_sample(self):
        main = json.loads((EVIDENCE/"frozen_kronecker_certificates.json").read_text())
        swaps = json.loads((EVIDENCE/"frozen_symmetric_certificates.json").read_text())
        expected = {str(n) for n in range(3,102,2) if n%7}
        self.assertEqual(set(main), expected)
        self.assertEqual(set(swaps), expected)
        self.assertEqual(sum(map(len,main.values()))+len(swaps),105)
        with tempfile.TemporaryDirectory() as d:
            base, side = Path(d)/"base.json", Path(d)/"side.json"
            base.write_text(json.dumps({k:v for k,v in main.items() if int(k)<=33}))
            side.write_text(json.dumps({k:v for k,v in swaps.items() if int(k)<=33}))
            out = self.replay("audit_kick_kronecker.py", base, "--transpositions", side, "--through", "33")
            self.assertIn("14 dimensions, 33 prime witnesses",out)

    def test_exact_finite_time_budgets(self):
        d = json.loads(self.replay("replay_preasymptotic_fourth.py"))
        self.assertEqual(d["min_bare_excess"],6)
        self.assertEqual(d["max_projective_period"],108)
        self.assertEqual(d["brute_kernel_checks"],88)
        self.assertLess(d["first_window_error_upper"],0.034)
