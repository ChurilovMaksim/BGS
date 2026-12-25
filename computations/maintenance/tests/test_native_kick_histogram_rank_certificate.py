"""Exact residue-field rank input for the arbitrary-degree congruence theorem."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
ROOT = Path(__file__).resolve().parents[3]
class NativeKickHistogramRankCertificate(unittest.TestCase):
    def test_exact_value_drift_quotient(self):
        command = [str(ROOT/'computations/verification/replay_native_kick_base_histogram_rank.py')]
        normal = subprocess.check_output([sys.executable,'-B',*command])
        optimized = subprocess.check_output([sys.executable,'-B','-OO',*command])
        explicit = subprocess.check_output([sys.executable,'-B',*command,str(ROOT)])
        self.assertEqual(normal,optimized)
        self.assertEqual(normal,explicit)
        result=json.loads(normal)
        self.assertEqual(result['status'],'PASS')
        self.assertEqual((result['rank_value'],result['rank_drift'],result['rank_combined']),(41,20,61))
        self.assertEqual(result['base_rank_mod_drift'],41)
if __name__=='__main__': unittest.main()
