"""Finite arithmetic ingredients for the analytic additive-rigidity proofs.

The full tower theorem also requires the independently reviewed p-adic join
and rematching arguments; this test does not infer a theorem from finite data.
"""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
VERIFY = ROOT / 'computations' / 'verification'

class NativeKickAdditiveRigidityCertificate(unittest.TestCase):
    def replay(self, filename):
        command = [str(VERIFY / filename), str(ROOT)]
        normal = subprocess.check_output([sys.executable, '-B', *command])
        if filename == 'replay_native_kick_full_b3.py':
            # The conservative import-closure policy protects this entry point.
            # Its ordinary exact finite replay remains the certificate.
            optimized = subprocess.run([sys.executable, '-B', '-OO', *command],
                                       capture_output=True, text=True, check=False)
            self.assertNotEqual(optimized.returncode, 0)
            self.assertEqual(optimized.stdout, '')
            self.assertIn('Verification requires assertions;', optimized.stderr)
        else:
            optimized = subprocess.check_output([sys.executable, '-B', '-OO', *command])
            self.assertEqual(normal, optimized)
        result = json.loads(normal)
        self.assertEqual(result['status'], 'PASS')
        return result

    def test_exact_pair_and_triple_inputs(self):
        pair = self.replay('replay_native_kick_sidon.py')
        self.assertEqual(pair['counts']['base_pair_sum_excess'][-1], 0)
        self.assertEqual(pair['counts']['derivative_proportional_pairs'][-1], 0)
        triple = self.replay('replay_native_kick_full_b3.py')
        self.assertEqual(triple['finite']['base_sums'], 12341)
        self.assertEqual(triple['finite']['dependent_subsets'], 0)
        self.assertEqual(triple['digit_moments'], {'2':861, '3':12341})

if __name__ == '__main__':
    unittest.main()
