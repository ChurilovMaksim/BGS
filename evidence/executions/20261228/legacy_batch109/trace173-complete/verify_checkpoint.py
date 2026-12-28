if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
D=P/'full_hardened'
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
intervals=json.loads((P/'b1_intervals.json').read_text())
assert len(intervals)==93 and intervals[0][0]==1 and intervals[-1][1]==81.57406988332305
assert all(x[0]<x[1] for x in intervals)
assert all(intervals[i][1]==intervals[i+1][0] for i in range(92))
assert digest(P/'b1_intervals.json')=='813e49acc7481a515d2d09a1a33fc3f1c046f81b9e23e8f2d9002f1dd2f938b1'
hashes={}
for line in (P/'checkpoint93.sha256').read_text().splitlines():
    h,p=line.split(maxsplit=1)
    assert p not in hashes
    hashes[p]=h
assert set(hashes)=={f'full_hardened/hardened_{i:03}.json' for i in range(93)}
rho=[]; C=[]
for i in range(93):
    p=D/f'hardened_{i:03}.json'
    assert digest(p)==hashes[p.relative_to(P).as_posix()]
    a=json.loads(p.read_text()); assert a['idx']==i and a['interval']==intervals[i]
    sub=a['subcases']; assert [r['a'] for r in sub]==list(range(4))
    for r in sub:
        assert r['valid'] is True and [r['e0'],r['e1']]==intervals[i]
        assert 0<=r['rho_in']<=r['rho'] and 0<=r['rho_out']<=r['rho'] and r['C']>0
    rho.append(max(F(r['rho']) for r in sub)+F(1,10**7))
    C.append(sum(F(r['C']) for r in sub)*F(1000001,1000000))
    assert rho[-1]<F('0.999820') and C[-1]<F('14300000')
# Index0 adopted from independent hardened trial, hence no interval-driver journal.
j=[json.loads(l) for l in (D/'journal.jsonl').read_text().splitlines()]
assert {r['i'] for r in j}==set(range(1,93)) and len(j)==92
assert all(r['mode']=='hardened' and r['sha256']==hashes[f"full_hardened/hardened_{r['i']:03}.json"] for r in j)
def ceildec(x,d):
    t=(x.numerator*10**d+x.denominator-1)//x.denominator
    return f'{t//10**d}.{t%10**d:0{d}d}'
print('FULL CHECKPOINT: 93/93 intervals; 372/372 fresh subcases, indices 0..92; 92 journal digests plus independent index0.')
print('rho upper',ceildec(max(rho),16),'at',rho.index(max(rho)))
print('C upper',ceildec(max(C),8),'at',C.index(max(C)))
print('Scalar receipt redecision only (not full interval recomputation); complete fresh hardened run 93/93; sparse arithmetic hypotheses retained.')
