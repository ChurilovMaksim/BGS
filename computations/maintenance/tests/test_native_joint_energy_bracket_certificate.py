"""Deterministic finite-field degree and determinant certificate for branch separation."""
from pathlib import Path
import subprocess
import sys
import unittest
ROOT=Path(__file__).resolve().parents[3]
class NativeJointEnergyBracketCertificate(unittest.TestCase):
    def test_exact_fibre_rank(self):
        path=str(ROOT/'computations/verification/replay_native_joint_energy_bracket_separation.py')
        normal=subprocess.check_output([sys.executable,'-B',path])
        optimized=subprocess.check_output([sys.executable,'-B','-OO',path])
        self.assertEqual(normal,optimized)
        self.assertIn(b'degrees D,C,G0,G1,den,raw,R,H,BM: 17 18 700 701 639 1367 1296 1295 1296',normal)
        self.assertIn(b'scalar moment Hankel determinant mod p: 143',normal)
        self.assertIn(b'R ef967a2b4516e7708d31a275a821e1a92beb5f80de0464a4c9b49e7d661dbd8f',normal)
if __name__=='__main__': unittest.main()
