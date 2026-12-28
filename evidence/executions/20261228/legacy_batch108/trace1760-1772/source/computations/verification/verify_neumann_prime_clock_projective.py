#!/usr/bin/env python3
"""Independent exact finite tomography, bispectrum, and two-prime fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from itertools import product,combinations_with_replacement
from math import prod
import random
rng=random.Random(4131704)
# Prime counts including arbitrary atom collisions and fixed-lane multiplicity.
checks=0
for p in (7,11,13,17,19):
 for j in range(150):
    f=Counter(rng.randrange(8)for _ in range(4))
    a=Counter(rng.randrange(10)for _ in range(rng.randrange(0,20)))
    C=Counter({k:p*a[k]+f[k]for k in a.keys()|f.keys()})
    assert {k:v%p for k,v in C.items()if v%p}==dict(f)
    checks+=len(C)
print('Prime orbit counts:',checks,'atom residues including collisions.')
# Sharp integer tomography checkerboards, including d=2 coordinate factors.
prime=[3,5,7,11,13,17,19]
checks=0
for k in range(1,8):
 P=prime[:k];M=prod(P)
 for dim in (1,2,3):
    for it in range(12):
        # choose two distinct tuples modulo each prime, then CRT
        coords=[]
        for p in P:
            a=tuple(rng.randrange(p)for _ in range(dim))
            while True:
                b=tuple(rng.randrange(p)for _ in range(dim))
                if b!=a:break
            coords.append((a,b))
        coeff=Counter()
        for bits in product((0,1),repeat=k):
            x=tuple(sum(coords[i][bit][j]*(M//p)*pow(M//p,-1,p)for i,(p,bit)in enumerate(zip(P,bits)))%M for j in range(dim))
            coeff[x]=(-1)**sum(bits)
        assert len(coeff)==2**k and sum(coeff.values())==0
        assert sum(v for v in coeff.values()if v>0)==2**(k-1)
        for p in P:
            C=Counter()
            for a,w in coeff.items():C[tuple(p*x%M for x in a)]+=w
            assert not any(C.values())
            checks+=1
print('Sharp CRT integer tomography:',checks,'collision-inclusive pushforward checks (dimension 1,2,3).')
# Rooted triple multisets for multisets with repetitions, compare every collision to rotation.
def trip(S,M):
 return Counter(((a-c)%M,(b-c)%M)for a in S for b in S for c in S)
def rotrep(S,M):
 return min(tuple(sorted((a-b)%M for a in S))for b in range(M))
checks=0;coll=0
for M in (5,7,11):
 for n in (2,3,4):
    seen={}
    for S in combinations_with_replacement(range(M),n):
        G=tuple(sorted(trip(S,M).items()))
        rr=rotrep(S,M)
        if G in seen:
            assert seen[G]==rr
            coll+=1
        else:seen[G]=rr
        for p in (5,7,11):
            powered=tuple(p*x%M for x in S)
            raw=trip(S,M);P=Counter()
            for (a,b),c in raw.items():P[(p*a%M,p*b%M)]+=c
            assert P==trip(powered,M)
        checks+=1
print('Repeated spectra and triple-ratio bispectrum:',checks,'multisets,',coll,'rotation collisions correctly recovered; exact power pushforward.')
# Two-prime root align when pq-powered set simple and no symmetry;
# test cross-root potential false matches explicitly.
checks=0
p,q=7,11; M=97;u,v=8,-5;assert u*p+v*q==1
for n in range(2,9):
 for it in range(60):
    S=rng.sample(range(M),n)
    C=[p*z%M for z in S];D=[q*z%M for z in S]
    for c in C:
     for d in D:
        Cr=[(x-c)%M for x in C];Dr=[(x-d)%M for x in D]
        Q={q*x%M:x for x in Cr};P={p*x%M:x for x in Dr}
        if Q.keys()!=P.keys():continue
        X=[(u*Q[k]+v*P[k])%M for k in Q]
        assert rotrep(X,M)==rotrep(S,M)
        checks+=1
print('Two-prime rooted Bezout recovery:',checks,'exact valid cross-root alignments.')
print('PASS independent prime-clock tomography.')
