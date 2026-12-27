if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import defaultdict
from math import gcd
# exact complex rational Fourier convolution independent of native checker
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
zero=(F(0),F(0))
r={0:F(1)}
for k,v in [(1,F(1,2)),(7,F(-1,2)),(6,F(-1,4)),(8,F(-1,4))]:r[k]=r[-k]=v
c={}
for k in range(-9,10):
    a=(F(abs(k)==7,2)+r.get(k,F(0))/10-F(k==0,10),F(r.get(k+1,0)-r.get(k-1,0),200))
    c[k,0]=a
    for l in (-1,1): c[k,l]=mul((F(1 if k%2==0 else -1)*r.get(k,0),0),(F(-3,1000),F(-4*l,1000)))
d=defaultdict(lambda:zero)
for (k,l),a in c.items():
    for (j,h),b in c.items(): d[k+j,l+h]=add(d[k+j,l+h],mul(a,b))
def moment(x,y):
    out=zero
    for (k,l),v in y.items():out=add(out,mul(v,x.get((-3*k-2*l,-4*k-3*l),zero)))
    return out
assert moment(c,d)==(F(-271,10**8),0)
assert moment(d,c)==(F(-289,10**8),0)
# Boolean inclusion-exclusion coefficients for proper connected components and whole cycle.
count=0
for m in range(2,13):
 for H in range(1,m):
    wins=[sum(1<<((j+s)%m) for j in range(H)) for s in range(m)]
    co=defaultdict(int)
    for mask in range(1,1<<m):
        cover=0
        for j in range(m):
            if mask>>j&1: cover|=wins[j]
        co[cover]+=(-1)**mask.bit_count()
    assert co[(1<<m)-1]==(H+1)*(m%(H+1)==0)-1
    assert all(abs(v)<=1 for k,v in co.items() if k!=(1<<m)-1)
    assert sum(co.values())==-1
    count+=len(co)
print('exact Fourier cubic moments and run-union coefficients',count)
# least periods and reflection overlaps, exact bistochastic asymmetric 3-state P
P=[[F(1,2),F(1,3),F(1,6)],[F(1,6),F(1,2),F(1,3)],[F(1,3),F(1,6),F(1,2)]]
def weight(w):
    z=F(1)
    for j,k in zip(w,w[1:]+w[:1]):z*=P[j][k]
    return z
count=0
for m in range(2,9):
    sm=F(0); diag=F(0); repeated=F(0); reflect=[F(0)]*m
    for w in product(range(3),repeat=m):
        rotations={w[j:]+w[:j] for j in range(m)}; d0=len(rotations); wt=weight(w)
        sm+=wt;diag+=d0*wt
        if d0<m:repeated+=wt
        for s in range(m):
            if all(w[i]==w[(s-i)%m] for i in range(m)): reflect[s]+=wt
        count+=1
    assert 0<=m*sm-diag<=m*m*3*F(1,2)**(m//2)
    assert all(x<=3*F(1,2)**((m-2)//2) for x in reflect)
print('closed cyclic/reflection checks',count)
# Prime digit Newton uniqueness independent exhaustive
for p in [7,11,41]:
 for k in [2,3]:
    seen={}
    for z in combinations_with_replacement(range(p),k):
        key=tuple(sum(x**j for x in z)%p for j in range(1,k+1))
        assert key not in seen
        seen[key]=z
    print('Newton certificates',p,k,len(seen))
# numeric exponent bounds as integer inequalities for all actual local orders
count=0
for s in range(8):
 for m in range(8,16):
    for Q in [41,1681,68921]:
        V=3*Q-3-2*s-m; W=2*Q-2-2*s-m
        assert Q-1+m<2*Q-2-s<V
        assert m<Q-1-s<W
        assert 40*Q+m>V
        assert 4*(Q-1)-7*s>V
        if Q>41:
            q=Q//41
            assert 3*Q-3-m+2*q-60>V
            assert 4*Q-q-32>V and 4*Q-55>V
        else: pass # actual branch orders checked separately below
        count+=1
print('local valuation inequalities',count)
import json
from pathlib import Path
table=json.loads((Path(__file__).resolve().parents[2] / 'record/audits/legacy_batch85_20261227/trace13481354_sidon.json').read_text())['table']
assert len(table)==41
assert max(120-2*c['s']-c['m'] for c in table)==105
print('actual branch first-join maximum', max(120-2*c['s']-c['m'] for c in table))
