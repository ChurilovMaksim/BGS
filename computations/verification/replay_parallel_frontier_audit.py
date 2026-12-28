#!/usr/bin/env python3
"""Run archived independent guards on a separately pinned draft branch.
These are finite controls, not proofs or claims registered on main.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import json,os,subprocess,sys
ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'record/audits/parallel_frontier_2d55a7a60_20261227/index.json'
d=json.loads(p.read_text());assert d['head']=='2d55a7a60c0b6f93185ef35712533dda71827972'
seen=set();env=os.environ.copy();env.pop('PYTHONOPTIMIZE',None);env['PYTHONDONTWRITEBYTECODE']='1';env['OPENBLAS_NUM_THREADS']='1';env['OMP_NUM_THREADS']='1'
for row in d['items']:
    ids=set(row['ids']);assert ids and not ids&seen;seen.update(ids)
    script=(ROOT/row['script']).resolve();assert script.is_relative_to(ROOT.resolve()) and script.is_file()
    r=subprocess.run([sys.executable,str(script)],cwd=script.parent,env=env,check=True,capture_output=True,text=True,timeout=300)
    print(min(ids),max(ids),len(ids),r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'PASS exit 0')
print('Independent finite guard packets for',len(seen),'distinct draft claim IDs; no registration or merge implication.')
