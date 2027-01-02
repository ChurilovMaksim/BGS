from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path

def require(c):
    if not c: raise RuntimeError('check failed')

def poly(fs):
    a=[Q(1)]
    for f in fs:
        b=[Q(0)]*(len(a)+1)
        for k,v in enumerate(a): b[k]+=v*(1-f); b[k+1]+=v*f
        a=b
    return a

def check(fs,q):
    hs=[]
    for t,f in enumerate(fs):
        a=poly(fs[:t]+fs[t+1:]); h=f*sum(v/Q(k+1) for k,v in enumerate(a) if k>=q)
        require(0<=h<=f/Q(q+1)); hs.append(h)
    require(sum(hs)==sum(poly(fs)[q+1:]))
    for t in range(len(fs)):
        shifted=fs[t:]+fs[:t]; a=poly(shifted[1:]); require(hs[t]==shifted[0]*sum(v/Q(k+1) for k,v in enumerate(a) if k>=q))
    return len(fs)+2

count=0
for m in range(1,6):
    for fs in product([Q(0),Q(1,3),Q(2,3),Q(1)],repeat=m):
        for q in range(m+1): count+=check(fs,q)

# scalar version of positive guide dilation inequalities; spectral calculus lifts them.
loss_checks=0
for s in (Q(1,1000),Q(1,10),Q(1,2),Q(1)):
    for a in range(101):
        f=Q(a,100); d=1-s*f; loss=1-d*d
        require((1-d)**2<=s*loss and s*f<=loss); loss_checks+=2

print(json.dumps({'palm_exact_checks':count,'positive_loss_checks':loss_checks,'scope':'finite exact polynomial identities and scalar positivity inequalities only'},sort_keys=True))
