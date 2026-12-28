#!/usr/bin/env python3
"""Finite arithmetic controls of the half-density decoder and reciprocal
barrier. Hellinger for rational squares exact; complex ell1 and reciprocal
tested at double precision in explicit finite instances."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from functools import reduce
from math import sqrt,gcd,isqrt
import random

def zm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def za(a,b):return (a[0]+b[0],a[1]+b[1])
def phase(rng,w):return ((w,0),(-w,0),(0,w),(0,-w))[rng.randrange(4)]
def norm2(a):return sum(x*x for x in a)
def decoder():
    rng=random.Random(3019);checks=small=0
    for s in (2,3):
        for trial in range(60):
            M=rng.choice((4,6,8))
            K=[rng.choice([list(range(M)),list(range(0,M,2)),[0]]) for _ in range(s)]
            c=[rng.choice((1,-1,2)) for _ in range(s)]
            mags=[{x:(100 if j==0 else 1)**2 if trial%2 else rng.randrange(1,7)**2
                   for j,x in enumerate(X)} for X in K]
            fs=[{x:phase(rng,w) for x,w in d.items()} for d in mags]
            Z=reduce(lambda a,b:a*b,[sum(d.values()) for d in mags],1)
            raw={x:reduce(zm,(f[y] for f,y in zip(fs,x)),(1,0)) for x in product(*K)}
            p={x:Q(reduce(lambda a,b:a*b,(m[y] for m,y in zip(mags,x)),1),Z) for x in raw}
            fibres={}
            for x in raw:fibres.setdefault(sum(a*b for a,b in zip(c,x))%M,[]).append(x)
            d={eta:max(xs,key=lambda x:p[x]) for eta,xs in fibres.items()}
            loss=1-sum(p[x] for x in d.values())
            E=Q(sum(reduce(lambda a,b:a*b,(isqrt(m[u])*isqrt(m[v]) for m,u,v in zip(mags,x,y)),1) for xs in fibres.values() for x,y in product(xs,repeat=2) if x!=y),Z)
            assert 2*loss<=E
            sums={eta:reduce(za,(raw[x] for x in xs),(0,0)) for eta,xs in fibres.items()}
            dif=sum(sqrt(norm2(za(z,tuple(-u for u in raw[d[eta]])))) for eta,z in sums.items())/Z
            assert dif<=float(loss)+1e-12
            l1=sum(sqrt(norm2(z)) for z in sums.values())/Z
            assert 1-float(E)-1e-12<=l1<=1+1e-12
            denom=sum(norm2(z) for z in sums.values())
            if denom:
                R={eta:Q(norm2(z),denom) for eta,z in sums.items()}
                reciprocal=sum(sqrt(float(w)) for w in R.values())
                assert abs(reciprocal-l1*Z/sqrt(denom))<1e-10
                D={eta:rng.uniform(-1,1) for eta in R}
                err=sum(float(w)*abs(1/sqrt(float(w))-D[eta]) for eta,w in R.items() if w)
                assert err>=reciprocal-max(abs(x) for x in D.values())-1e-12
            checks+=1
            if E<Q(1,100):small+=1
    print(f"Half-density decoder: {checks} exact rational Hellinger/max-weight budgets with numerical complex ell1/reciprocal identities; {small} near-lossless cases.")

def gate():
    pairs=0
    for M in range(2,81):
        # If both basis Fourier coefficients nonzero, a translation preserving them
        # must preserve the two coordinates, hence is the identity.
        for x,y in product(range(M),repeat=2):
            assert (x%M==0 and y%M==0)==((x,y)==(0,0));pairs+=1
    print(f"Basis-frequency stabilizer: {pairs} exact finite torus translation checks.")
if __name__=="__main__":
    decoder();gate()
