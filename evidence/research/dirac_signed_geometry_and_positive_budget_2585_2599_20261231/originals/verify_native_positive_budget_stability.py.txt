#!/usr/bin/env python3
"""Finite exact constituents, not the analytic Ward or asymptotic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import random, json

def integ(p, a, b):
    return sum(c*(b**(k+1)-a**(k+1))/Q(k+1) for k,c in enumerate(p))
A=2*integ([0,0,0,0,Q(96)**2],Q(0),Q(1,4))
b=4*integ([0,0,0,Q(32),0,0,-Q(1024)],Q(0),Q(1,4))
assert A==Q(18,5) and b==Q(5,56)
point=0; canonical=0
for d in map(lambda j: Q(j,240),range(961)):
    for z in map(lambda j: Q(j,80),range(41)):
        assert max(0,z-d)<=z*(1-d)**2
        point+=1
    for t in map(lambda j: Q(j,80),range(100,141)):
        assert max(0,d-t)<=(d-1)**2/(4*(t-1))<=(d-1)**2
        canonical+=1
# Exact covariance from an arbitrary signed finite profile has Toeplitz PSD.
# Nonnegative profiles in particular produce a positive measure.
rng=random.Random(582901); corr=0; covering=0; adverse=0
for _ in range(160):
    n=rng.randrange(2,11); a=[Q(rng.randrange(0,20),rng.randrange(1,8)) for i in range(n)]
    sig={h:sum(a[i]*a[i+h] for i in range(n) if 0<=i+h<n) for h in range(-n+1,n)}
    for r in range(1,8):
        def tri(h):return sum(max(0,r-abs(k-h))*v for k,v in sig.items())
        z=tri(0)
        for h in range(-2*n,2*n+1):
            v=tri(h); assert 0<=v<=z;corr+=1
            mass=sum(v for k,v in sig.items() if 2*abs(k-h)<=r)
            assert r*mass<=2*v;covering+=1
        # Positive but not PSD: triangle around an isolated distant pair exceeds at origin.
        bad={2*r:Q(1),-2*r:Q(1)}
        assert sum(max(0,r-abs(k-2*r))*v for k,v in bad.items())>sum(max(0,r-abs(k))*v for k,v in bad.items());adverse+=1
print(json.dumps({'A':str(A),'b':str(b),'pointwise':point,'canonical':canonical,'triangle_covariance':corr,'triangle_covering':covering,'nonPSD_adverse':adverse},sort_keys=True))
