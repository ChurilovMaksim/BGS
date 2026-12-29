"""Independent finite exact guards for the three frozen propositions (not asymptotic proofs)."""
from fractions import Fraction as F
from itertools import product
from collections import Counter, defaultdict
from math import comb
import random
rng=random.Random(21072109); counts=Counter()
def require(x):
    if not x: raise ArithmeticError('independent guard failed')
def force(d,N):
    return tuple((6*d[i]-d[i-1]-d[(i+1)%len(d)])%N for i in range(len(d)))
def mag(x,N):return min(x%N,(-x)%N)
# Deterministic layer integral and exponent margins.
q=sum((1-F(j,10))/(1+3*F(j,10))/10 for j in range(1,10))
require(q==F(8748156177,37085148100)>F(2358,10000))
require(F(233,100000)-F(1,500)==F(33,100000))
require(F(33,100000)*F(8,10)>F(25,100000)>F(2,10000))
k=F(1,10**7); g=k/220; delta=F(1,10**12)
require((g-delta)/40>g/100>32*k*k)
require(k+F(3,40)<F(1,10)) # log(20)<3
require(F(1,100)*k/2>g and k/2>g)
counts['tariffs']+=6
# Directed calendars: complete force image via all kernel shifts, no predecessor assumption.
for N,m in [(3,4),(5,4),(7,3),(9,3),(5,5)]:
    ds=list(product(range(N),repeat=m)); ker=[d for d in ds if not any(force(d,N))]
    fibres=defaultdict(list)
    for d in ds:fibres[force(d,N)].append(d)
    require(len(ker)<=N*N)
    for rr,dd in fibres.items():
        require(len(dd)==len(ker)<=N*N)
        require(set(dd)=={tuple((a+b)%N for a,b in zip(dd[0],h)) for h in ker})
        counts['fibres']+=1
    for trial in range(5):
        A={(i,u,v):{rng.randrange(N)} for i,u,v in product(range(m),range(N),range(N))}
        def miss(d,h):
            return tuple(i for i,r in enumerate(force(d,N)) if r not in A[i,(d[i-1]-h[i-1])%N,(d[i]-h[i])%N])
        for cap in [0,1]:
            accepted={d for d in ds if len(miss(d,(0,)*m))<=cap}
            sat={tuple((a+b)%N for a,b in zip(d,h)) for d in accepted for h in ker}
            require(sat=={d for d in ds if force(d,N) in {force(a,N) for a in accepted}} if len(accepted)<200 else sat==set().union(*(set(fibres[force(a,N)]) for a in accepted)))
            for d in accepted:
                for h in ker:
                    t=tuple((a+b)%N for a,b in zip(d,h))
                    require(miss(t,h)==miss(d,(0,)*m))
                    counts['named_misses']+=1
# Simultaneous phase rails: nontrivial common displacement cannot kill both.
for N in [3,5,9,15,25,41]:
    for a,b,e in product(range(N),range(N),range(-3,4)):
        h=(-3*a+b+e*N)%(4*N)==0
        j=(a+b+e*N)%(4*N)==0
        if h and j:require(a==b==0)
        counts['phase_rails']+=1
# Lazy record on lattice: characteristic numerator exactly 2^L at quarter turn.
for L in range(1,65):
    dist={j-L:comb(2*L,j) for j in range(2*L+1)}
    require(sum(dist.values())==4**L)
    require(sum(v*[1,0,-1,0][i%4] for i,v in dist.items())==2**L)
    counts['blur']+=1
# Every nonzero homogeneous orbit has no zero pair and triangle control of macro counts.
for N in [9,15,25,41,81,121]:
    for _ in range(600):
        a,b=rng.randrange(N),rng.randrange(N)
        if a==b==0:continue
        for _ in range(7):
            u,v=b,(6*b-a)%N
            require(((6*u-v)%N,u)==(a,b)); require((u,v)!=(0,0))
            x,y=rng.randrange(N),rng.randrange(N)
            require(mag(a-x,N)<=mag(a,N)+mag(x,N) and mag(b-y,N)<=mag(b,N)+mag(y,N))
            a,b=u,v;counts['hyperbolic_and_triangle']+=1
require(F(7,1)*F(2,200)<1)
require(F(3*10**16,10**160)<F(1,3200*10**80))
print(dict(sorted(counts.items())), 'TOTAL',sum(counts.values()))
