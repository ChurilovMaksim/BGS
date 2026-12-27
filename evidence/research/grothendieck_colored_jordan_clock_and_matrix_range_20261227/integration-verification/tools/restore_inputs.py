#!/usr/bin/env python3
"""Rehydrate all 25 original peer-reviewed/submitted sources from a repository checkout."""
from pathlib import Path
import argparse,hashlib,json
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();h=lambda b:hashlib.sha256(b).hexdigest();r=a.repo.resolve();o=a.out.resolve();assert not o.is_relative_to(r);e=r/'evidence/research/grothendieck_colored_jordan_clock_and_matrix_range_20261227';f=e/'frozen-1836-1840.json';m=json.loads(f.read_bytes());assert h(f.read_bytes())=='2252dbd28e59b59eb71492d641a54e6c1cdde34235863641c5dca7e2cdc5b6a4';v=json.loads((e/'exact-submissions.json').read_bytes());assert v.keys()==m['sha256'].keys() and len(v)==25;o.mkdir(exist_ok=True,parents=True)
for n,x in v.items():
 b=x['original_utf8'].encode();assert Path(n).name==n and h(b)==x['sha256']==m['sha256'][n] and (not (o/n).exists() or (o/n).read_bytes()==b);(o/n).write_bytes(b)
assert not (o/f.name).exists() or (o/f.name).read_bytes()==f.read_bytes();(o/f.name).write_bytes(f.read_bytes());print('PASS: 25 original raw inputs and their exact immutable freeze recovered.')
