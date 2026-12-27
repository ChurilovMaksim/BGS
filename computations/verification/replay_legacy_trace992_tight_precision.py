#!/usr/bin/env python3
"""Reproduce the claimed narrow N=41 transverse interval at S=10**19."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    pilot = 'replay_native_hard_pilot_and_bare_center_blocks.py'
    main = 'replay_native_finite_long_cut_certificates.py'
    source = (here / pilot).read_text()
    old, new = 'D=len(PTS); S=10**17', 'D=len(PTS); S=10**19'
    assert source.count(old) == 1
    # Everything else, including interval arithmetic and matrix proof, is
    # byte-identical to the maintained verifier. The broader maintained
    # default remains unchanged; isolate this refinement in a temporary dir.
    code = '''
import json
from fractions import Fraction as F
import replay_native_hard_pilot_and_bare_center_blocks as p
import replay_native_finite_long_cut_certificates as c
assert p.S == c.S == 10**19
result = c.long_universal_guard()
lo, hi = map(F, result['rational_contract_bare'])
radius = F(2721, 10**72)
assert F('8.987799598186') < lo-radius <= hi+radius < F('8.987799605081')
print(json.dumps(result, sort_keys=True))
print('Rational bare enclosure', lo, hi, 'literal transfer radius <=', radius, 'original claimed narrow enclosure PASS')
'''
    with tempfile.TemporaryDirectory(prefix='bgs-trace992-precision-') as d:
        temp = Path(d)
        (temp / pilot).write_text(source.replace(old, new))
        shutil.copy2(here / main, temp / main)
        env = dict(os.environ)
        env['PYTHONPATH'] = str(here) + os.pathsep + env.get('PYTHONPATH', '')
        subprocess.run([sys.executable, '-c', code], cwd=temp, env=env, check=True)
