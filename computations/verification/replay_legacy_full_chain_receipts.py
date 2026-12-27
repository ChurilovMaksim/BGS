#!/usr/bin/env python3
"""Fail-closed exact verification of archived full fresh chain receipts.
The portable Arb aggregation/replay is separate; these checks do not replace
raw matrix computation or the standing exact operator hypotheses.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,re,math
from collections import Counter
R=Path(__file__).resolve().parents[2];P=R/'evidence/executions/20261227/legacy_batch98/trace326'
def read(p):return json.loads(p.read_text())
def ball(s):
 m=re.fullmatch(r'\[([+-]?[0-9.eE+-]+)\s*\+/-\s*([0-9.eE+-]+)\]',s.strip());assert m,s
 x,y=map(F,m.groups());assert y>=0;return x-y,x+y
for l in (P/'complete_artifacts.sha256').read_text().splitlines():
 expected,n=l.split(maxsplit=1);f=(P/n).resolve();assert f.is_relative_to(P.resolve()) and f.is_file();assert hashlib.sha256(f.read_bytes()).hexdigest()==expected,n
for l in (P/'portable/PACKAGE.sha256').read_text().splitlines():
 expected,n=l.split(maxsplit=1);f=(P/'portable'/n).resolve();assert f.is_relative_to((P/'portable').resolve()) and f.is_file();assert hashlib.sha256(f.read_bytes()).hexdigest()==expected,n
rows=[json.loads(l) for l in (P/'full_replay.jsonl').read_text().splitlines()];key=lambda r:(r['kind'],r['name'],r['h'],r['s'],r['G'],tuple(r['e']));keys=set(map(key,rows));assert len(rows)==len(keys)==3660
base=R/'evidence/executions/20261101/lineNgas/N21/logs';archive=[json.loads(l) for f in sorted(base.glob('convC_replay_p*.jsonl'))+sorted(base.glob('convC_ext_16_60_p*.jsonl')) for l in f.read_text().splitlines()];assert keys=={key(r) for r in archive if r['G']<=36}
counts=Counter(r['kind'] for r in rows);assert counts['pair']==3450 and counts['short']==200 and counts['single']+counts['single_eps']==10
for r in rows:
 for w in 'AB':assert len(r[w]['mid'])==2 and all(math.isfinite(x) for x in r[w]['mid']) and math.isfinite(r[w]['rad']) and r[w]['rad']>=0
s=read(P/'full_replay_summary.json');assert s['complete'] and s['rows']==3660
low=ball(s['low'])[1];box=ball(s['box'])[1];assert low<F('2.2102e-6') and box<F('2.712658e-6')
t=read(P/'N21/logs/tail_DT_36_60_KK16.json');up=lambda x:F(math.nextafter(x,math.inf));tail=sum(up(t['T_by_G'][str(g)]) for g in range(37,61));rem=up(t['remainder']);assert tail<F('1.0843e-7') and rem<F('3.1e-13') and low+box+tail+rem<F('5.0313e-6') and ball(s['total'])[1]<F('5.0313e-6')
coord=read(P/'coord_bridge.json');assert ball(coord['disk_upper'])[1]<F(coord['mus_old']) and ball(coord['RA_whole_upper'])[1]<F(coord['RA_old']) and len(coord['samples'])==512
inputs=read(P/'input_bridge.json');assert inputs['D']==495 and inputs['K']==55 and inputs['blocks']==477 and inputs['entries']==1442925 and inputs['coefficients']==61
z=read(P/'digit_bridge.json');assert z['complete'] and z['windows']==7370 and z['positions']==415700 and z['zero_noise']==175 and z['wrapped_representatives']==3 and F(z['max_zero_error'])*30*8<F('1e-143')
n=[json.loads(l) for l in (P/'nh/logs/nh_fp_p0.jsonl').read_text().splitlines()];assert len(n)==2048 and {r['k'] for r in n}==set(range(2048));q=read(P/'fresh_quad_partition.json');assert q['cells']==30364 and ball(q['margin'])[0]>0
print('PASS: all 3660 raw row keys, 2048 table rows, archived digests, exact final scalar redecision; raw CA-fp/Arb commands in portable bundle.')
