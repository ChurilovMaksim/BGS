if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt,nextafter,inf
from pathlib import Path
from collections import Counter
import json
root=Path(__file__).resolve().parents[2] / 'evidence/executions/20261101/lineNgas/N21/logs'
R=[json.loads(l) for f in sorted(root.glob('convC_replay_p*.jsonl')) for l in f.open()]
X=[json.loads(l) for f in sorted(root.glob('convC_ext_16_60_p*.jsonl')) for l in f.open()]
print('rows',len(R),len(X))
assert len(R)==1560 and len(set(r['k'] for r in R))==1560
assert len({(r['name'],r['h'],r['s'],r['G']) for r in X})==len(X)
assert all(sum(r['G']==g for r in X)==100 for g in range(16,37))
# Rational complex disk arithmetic, record radius is E on both real/imag
# as used by referee (disk radius sqrt2 E conservative).
def q(x):return F(x)
def sqrt_upper(x):
    assert x>=0
    S=10**45
    return F(isqrt(x.numerator*S*S//x.denominator)+1,S)
def cmod(a):return sqrt_upper(a[0]**2+a[1]**2)
def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def disk(w):
    x=tuple(q(v) for v in w['mid']); rad=q(nextafter(w['rad'],inf))*(1+F(1,2**40))
    return x,sqrt_upper(2*rad**2)
def dp(a,b):
    x,r=a;y,s=b
    return cmul(x,y),cmod(x)*s+cmod(y)*r+r*s
def W(r):
    a=dp(disk(r['A']),disk(r['B']))
    return dp(dp(a,a),a)
S={(r['name'],int(r['kind']=='single_eps')):W(r) for r in R if r['kind'] in ['single','single_eps']}
def diff(r):
    x,a=W(r);i,j=r['name'].split('+');y,b=dp(S[(i,0)],S[(j,r['h'])])
    return cmod(tuple(v-w for v,w in zip(x,y)))+a+b
total1=sum(diff(r) for r in R if r['kind']=='pair')
total2=sum(diff(r) for r in X if 16<=r['G']<=36)
print('disk upper G<=15',float(total1),'16..36',float(total2))
# Independent final scalar aggregation over archived analytic per-G bounds.
f=json.load(open(root/'final_delta_v2.json'))
T=sum(q(nextafter(v,inf)) for v in f['analytic_by_G'].values())
tail=q(nextafter(f['remainder_G_gt_60'],inf))
print('analytic sum 37..60',float(T),'tail',float(tail))
print('total from disk + analytic',float(total1+total2+T+tail))
assert total1<F('2.2102e-6') and total2<F('2.712658e-6') and T<F('1.0843e-7') and tail<F('3.1e-13')
print('all registered scalar limits pass exactly')
