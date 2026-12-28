"""Exact finite cyclic excursion and multivariate signed coefficient controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import comb
import random


def add(a,b):
    z=defaultdict(F,a)
    for k,v in b.items(): z[k]+=v
    return {k:v for k,v in z.items() if v}
def mul(a,b):
    z=defaultdict(F)
    for k,v in a.items():
        for l,w in b.items():
            assert not k&l # chronological disjoint variables only
            z[k|l]+=v*w
    return {k:v for k,v in z.items() if v}
def norm(a): return sum(map(abs,a.values()),F(0))
def matmul(a,b): return [[add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]

# Exact cyclic binary entry-date and length representation: each mixed sequence
# is identified uniquely by entry dates and lengths, including wraparound.
cyclic=0
for m in range(2,15):
    seen=set()
    for bits in product(range(2),repeat=m):
        if len(set(bits))==1: continue
        entries=tuple(t for t in range(m) if bits[t] and not bits[(t-1)%m])
        lengths=[]
        for t in entries:
            h=1
            while bits[(t+h)%m]: h+=1
            lengths.append(h)
        key=(entries,tuple(lengths))
        assert key not in seen;seen.add(key)
        back=[0]*m
        for t,h in zip(*key):
            for k in range(h):
                assert not back[(t+k)%m]
                back[(t+k)%m]=1
        assert tuple(back)==bits
        cyclic+=1

# Exact rational signed 2-block polynomials with independent variables at every date.
# Direct chronological matrix product vs all binary paths; coefficientwise
# signed discrepancy and geometric mixed-excursion budget including wraparound.
rng=random.Random(20261227)
checks=0
for _ in range(60):
    m=rng.randrange(2,9);N=rng.randrange(20,100)
    lam=1-F(1,N); eps=F(1,N*N); rho=F(3,5)
    A=[]; Q=[]
    for t in range(m):
        k=1<<t; q={0:1-F(1,N),k:F(1,N)}
        ar={i:lam*v for i,v in q.items()}; ar=add(ar,{0:eps,k:-eps})
        b={0:F(rng.choice([-1,1]),2*N),k:F(rng.choice([-1,1]),2*N)}
        c={0:F(rng.choice([-1,1]),2*N*N),k:F(rng.choice([-1,1]),2*N*N)}
        d={0:F(1,2),k:F(rng.choice([-1,1]),10)}
        A.append([[ar,c],[b,d]]); Q.append(q)
    B=[[{0:F(1)},{}],[{},{0:F(1)}]]
    for At in A: B=matmul(At,B)
    direct=add(B[0][0],B[1][1]); allpaths={}; mixed={}; mixed_norm=F(0)
    for bits in product(range(2),repeat=m):
        path={0:F(1)}
        for t in range(m):path=mul(A[t][bits[(t+1)%m]][bits[t]],path)
        allpaths=add(allpaths,path)
        if len(set(bits))==2: mixed=add(mixed,path);mixed_norm+=norm(path)
    assert direct==allpaths
    ab=max(norm(x[0][0]) for x in A); bc=max(norm(x[1][0]) for x in A)*max(norm(x[0][1]) for x in A)
    rr=max(norm(x[1][1]) for x in A); assert rr==rho
    budget=max(F(1),ab)**m*sum((comb(m,k)*(bc/(1-rho))**k for k in range(1,m+1)),F(0))
    assert norm(mixed)<=mixed_norm<=budget
    ideal={0:lam**m}
    for q in Q: ideal=mul(ideal,q)
    discrepancy=norm(add(direct,{k:-v for k,v in ideal.items()}))
    assert discrepancy<=2*m*eps*max(F(1),ab)**m+budget+rho**m
    checks+=1

# Exact categorical switch and overlap controls; each isolated collision has
# two switches, total probability of any adjacency at most m(J/N)^2.
calendar_cases=0
for N in (10,30,100):
    for J in (1,2,3):
        for m in range(2,8):
            bad=F(0);mix=F(0);mass=F(0)
            for cs in product(range(J+1),repeat=m):
                j=sum(c>0 for c in cs)
                w=F(1,N)**j*(1-F(J,N))**(m-j);mass+=w
                badadj=any(cs[t] and cs[(t+1)%m] for t in range(m))
                switches=sum(cs[t]!=cs[(t+1)%m] for t in range(m))
                if badadj:bad+=w
                else:assert switches==2*j
                if j==m:mix+=w
                calendar_cases+=1
            assert mass==1 and bad<=m*F(J,N)**2 and mix==F(J,N)**m
print('Exact cyclic entry/run cases:',cyclic,'signed multivariate trace/budget cases:',checks,'categorical switches/overlap cases:',calendar_cases)
print('PASS: finite coefficient and combinatorial kernels; not native asymptotic simulation.')
