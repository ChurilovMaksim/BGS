#!/usr/bin/env python3
"""Verify exact historical #603 compiler receipt; no new Lean invocation."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
HERE = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--root', type=Path, default=HERE.parents[3])
a = p.parse_args()
r = json.loads((HERE / 'receipt.json').read_text())

def check(ok, text):
    if not ok:
        raise ValueError(text)

def sha(b):
    return hashlib.sha256(b).hexdigest()
raw = gzip.decompress((HERE / 'job.log.gz').read_bytes())
check(len(raw) == r['log_bytes'] and sha(raw) == r['log_sha256'], 'log digest')
lines = raw.decode().splitlines()
check(r['tested_merge'] in raw.decode(), 'tested checkout missing from log')
check(f"Build completed successfully ({r['lake_jobs']} jobs)." in raw.decode(), 'build success missing')
for key in ('head', 'tested_merge'):
    b = gzip.decompress((HERE / (key + '.commit.gz')).read_bytes())
    check(hashlib.sha1(b'commit ' + str(len(b)).encode() + b'\0' + b).hexdigest() == r[key], 'commit SHA ' + key)
    check(b.startswith(('tree ' + r['tree'] + '\n').encode()), 'commit tree ' + key)
    check(subprocess.check_output(['git', '-C', str(a.root), 'rev-parse', r[key] + '^{tree}']).decode().strip() == r['tree'], 'git tree ' + key)
for path, digest in r['source_sha256'].items():
    source = subprocess.check_output(['git', '-C', str(a.root), 'show', r['head'] + ':' + path])
    check(sha(source) == digest, 'source digest ' + path)
for entry in r['module_build']:
    check(lines[entry['line'] - 1] == entry['raw'] and 'Built Bgs.NativeCanonicalBandStatement ' in entry['raw'], 'module build line')
for name, entries in r['individual_axiom_disclosures'].items():
    check(len(entries) == 1, 'expected one print ' + name)
    for entry in entries:
        check(lines[entry['line']-1] == entry['raw'] and f"'Bgs.NativeCanonicalBandStatement.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" in entry['raw'], 'axiom disclosure ' + name)
print('PASS exact historical #603 source/tree/log and', len(r['individual_axiom_disclosures']), 'individual auxiliary theorem prints; canonicalTarget remains open')
