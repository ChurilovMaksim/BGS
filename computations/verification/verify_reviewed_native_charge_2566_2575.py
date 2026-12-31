#!/usr/bin/env python3
"""Fresh finite replays of the exact native winding and circular heat packet, 2566--2575."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import json
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'computations/maintenance'))
from reviewed_native_packet_runner import run
if __name__ == '__main__':
    print(json.dumps(run(ROOT,ROOT/'evidence/research/dirac_native_charge_and_circular_heat_2566_2575_20261231/program_manifest.json'),sort_keys=True))
