#!/usr/bin/env python3
"""Fail-closed optional replay lane; no changes to normal CI or evidence status."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; optimization forbidden.')
import argparse
import hashlib
from importlib.metadata import PackageNotFoundError, version
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / 'computations/verification/legacy_receipt_replay.py'
MANIFEST = Path(__file__).with_name('curated_legacy_light.json')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--list', action='store_true')
    p.add_argument('--manifest', type=Path, default=MANIFEST)
    a = p.parse_args()
    m = json.loads(a.manifest.read_text())
    if m['schema'] != 1 or not m['claims'] or not 0 < m['timeout_seconds'] <= 150:
        raise ValueError('Invalid curated manifest')
    if digest(RUNNER) != m['runner_sha256']:
        raise ValueError('Runner changed: inspect before execution')
    for name, expected in m['receipt_sha256'].items():
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or digest(path) != expected:
            raise ValueError(f'Historical receipt changed: {name}')
    argv = [sys.executable, str(RUNNER), '--timeout', str(m['timeout_seconds'])]
    for claim in m['claims']:
        argv += ['--claim', claim]
    env = os.environ.copy()
    env.pop('PYTHONOPTIMIZE', None)
    env.update(PYTHONDONTWRITEBYTECODE='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', SYMPY_GROUND_TYPES='python')
    selected = subprocess.run(argv+['--list'], cwd=ROOT, env=env, check=True, capture_output=True, text=True)
    replay_rows = json.loads(selected.stdout)['replays']
    if replay_rows != m['replays']:
        raise ValueError('Replay selection or code hashes changed: review the explicit allowlist before executing')
    covered = {claim for row in replay_rows for claim in row['claims']}
    if covered != set(m['claims']) or len(m['claims']) != len(covered):
        raise ValueError('One or more requested claims are missing or duplicated')
    if a.list:
        print(selected.stdout, end='')
        return 0
    for distribution, expected in [('numpy', '2.3.5'), ('sympy', '1.14.0'), ('python-flint', '0.8.0')]:
        try:
            actual = version(distribution)
        except PackageNotFoundError as error:
            raise RuntimeError(f'Missing {distribution}; install requirements-legacy-light.txt') from error
        if actual != expected:
            raise RuntimeError(f'{distribution} {actual}, expected {expected}; use the pinned optional environment')
    return subprocess.run(argv, cwd=ROOT, env=env).returncode

if __name__ == '__main__':
    raise SystemExit(main())
