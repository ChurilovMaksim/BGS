"""Finite constituent checks of affine symmetric half-orbit absolute deletion."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import combinations
import math, random, cmath
import numpy as np

L=np.array([[3,-4],[-2,3]],dtype=np.int64)
Li=np.array([[3,4],[2,3]],dtype=np.int64)
I=np.eye(2,dtype=np.int64)
R=np.diag([1,-1]);C=np.array([[1,-2],[-1,1]],dtype=np.int64)
assert np.array_equal(C@C,L) and np.array_equal(L@Li,I)
assert np.array_equal(R@L@R,Li)

def power(A,k):
    if k<0:
        a,b=A[0];c,d=A[1];det=int(a*d-b*c);assert abs(det)==1
        return power(np.array([[d,-b],[-c,a]],dtype=np.int64)*det,-k)
    Q=I.copy()
    for _ in range(k):Q=Q@A
    return Q

def points(m):
    A=power(L,m)-I;a,b=A[0];c,d=A[1];det=int(a*d-b*c);D=abs(det)
    adj=np.array([[d,-b],[-c,a]],dtype=np.int64)*(1 if det>0 else -1)
    gens=[tuple(adj[:,j]%D)for j in range(2)]
    X={(0,0)};q=deque(X)
    while q:
        x=q.popleft()
        for g in gens:
            y=((x[0]+g[0])%D,(x[1]+g[1])%D)
            if y not in X:X.add(y);q.append(y)
    assert len(X)==D
    V=np.array(sorted(X),dtype=np.int64)
    assert not np.any((V@A.T)%D)
    return D,V

reversors=[sgn*power(L,k)@base@R for sgn in (-1,1) for k in (0,1) for base in (I,C)]
commuters=[-I,C,-C,L@(-I),L@C,L@(-C)]
for B in reversors:assert np.array_equal(B@L,Li@B)
for B in commuters:assert np.array_equal(B@L,L@B)

fibers=pairchecks=identity_cases=0
for m in range(2,6):
    D,X=points(m);h=m//2
    plus=[(X@power(L,j).T)%D for j in range(h)]
    minus=[(X@power(L,-j).T)%D for j in range(h)]
    second=[(X@power(L,h+j).T)%D for j in range(h)]
    for mode,Bs in [('rev',reversors),('half',commuters)]:
        for B in Bs:
            base=X if mode=='rev' else second[0]
            v=(base-X@B.T)%D
            target=minus if mode=='rev' else second
            for j in range(h):
                vj=(v@power(L,-j if mode=='rev' else j).T)%D
                assert np.array_equal((plus[j]@B.T+vj)%D,target[j])
                identity_cases+=len(X)
            idx=defaultdict(list)
            for k,vv in enumerate(v):idx[tuple(vv)].append(k)
            # integer exact conservative delta from full Lipschitz bounds
            db=1+int(np.max(np.sum(abs(B),axis=1)))+int(np.max(np.sum(abs(power(B,-1)),axis=1)))
            denom=100*db*9
            for xs in idx.values():
                fibers+=1
                if len(xs)<2:continue
                # all distinct fiber pairs must separate on either half at fixed delta
                jj=np.array(list(combinations(xs,2)),dtype=np.int64)
                sep0=np.zeros(len(jj),dtype=np.int64);sep1=sep0.copy()
                for j in range(h):
                    for arr,sep in [(plus[j],sep0),(target[j],sep1)]:
                        diff=(arr[jj[:,0]]-arr[jj[:,1]])%D
                        dist=np.max(np.minimum(diff,D-diff),axis=1)
                        sep[:]=np.maximum(sep,dist)
                assert np.all(sep0*denom>D) and np.all(sep1*denom>D)
                pairchecks+=len(jj)

# Conjugate arbitrary bounded positive/negative reversing exponents to 0/1.
# Exact modular equality, including shifted affine centers.
rng=random.Random(20261227);conjugacy_cases=0
for m in range(2,6):
    D,X=points(m)
    for _ in range(200):
        B0=rng.choice([R,-R,C@R,-C@R]);s=rng.randrange(-8,9);B=power(L,s)@B0;x=X[rng.randrange(len(X))]
        v=(x-B@x)%D;k=-(s//2);xp=(power(L,k)@x)%D;vp=(power(L,k)@v)%D
        Bp=power(L,s+2*k)@B0
        assert s+2*k in (0,1)
        assert np.array_equal((Bp@xp+vp)%D,xp)
        conjugacy_cases+=1

# Exact rational half-sum duplication/gap bookkeeping for arbitrary potential
# values and both parities; include the commuting shifted second half.
weights_cases=0
for m in range(2,101):
    h=m//2
    for _ in range(8):
        p=[F(rng.randrange(-100,101),100)for _ in range(m)]
        S=sum(p);a=sum(p[:h]);b=sum(p[(-j)%m]for j in range(h));c=sum(p[h:2*h])
        assert abs(S-a-b)<=3*max(map(abs,p))
        assert abs(S-a-c)<=max(map(abs,p))
        weights_cases+=1

# Exact midpoint gap sign and Hellinger event split, on rational positive
# amplitudes (constituent inequality, not physical stochastic dynamics).
cs_cases=0
for _ in range(500):
    n=rng.randrange(2,20)
    aa=[F(rng.randrange(0,20),100)for i in range(n)]
    bb=[F(rng.randrange(0,20),100)for i in range(n)]
    mask=[rng.choice([True,False])for i in range(n)]
    s=sum(x*y for x,y,flag in zip(aa,bb,mask)if flag)
    t=sum(x*y for x,y,flag in zip(aa,bb,mask)if not flag)
    ea=sum(x*x for x,flag in zip(aa,mask)if flag);eb=sum(x*x for x,flag in zip(bb,mask)if not flag)
    total_a=sum(x*x for x in aa);total_b=sum(x*x for x in bb)
    assert s*s<=ea*total_b and t*t<=total_a*eb
    assert (s+t)**2<=2*(ea*total_b+total_a*eb)
    cs_cases+=1

print('Exact affine root fibers:',fibers,'half-Bowen pair separation checks:',pairchecks,'affine date identities:',identity_cases)
print('Exact conjugacy reduction:',conjugacy_cases,'half-potential parity sums:',weights_cases,'half-affinity Cauchy splits:',cs_cases)
print('PASS: finite structural constituents only; literal Gibbs/pressure asymptotic remains analytic proof.')
