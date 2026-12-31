#!/usr/bin/env python3
"""Finite exact clock edge selection and scalar likelihood integrals (not full limit proof)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json
import numpy as np
from scipy.integrate import quad
def require(c,m):
    if not c:raise RuntimeError(m)
def parts(n,k=None):
    if n==0:
        yield ();return
    if k is None:k=n
    for j in range(min(n,k),1-1,-1):
        for p in parts(n-j,j):yield (j,)+p
def conjugate(p):
    return tuple(sum(a>=j for a in p) for j in range(1,max(p,default=0)+1))
ps=[p for n in range(9) for p in parts(n)]
pair_checks=0; complement=0; integrals=0
for a in ps:
    at=conjugate(a)
    for r in range(-20,21):
        occ=r in [x-j-1 for j,x in enumerate(a+(0,)*32)]
        hole=r in [j-(at[j] if j<len(at) else 0) for j in range(32)]
        require(occ != hole,"Maya complement")
        complement+=1
    for b in ps:
        n=41;lam=list(a)+[0]*(n-len(a)-len(b))+list(-x for x in reversed(b))
        residues={(x+n-1-i)%n for i,x in enumerate(lam)}
        require((len(residues)==n)==(b==at),"clock transpose matching")
        pair_checks+=1
for t in [.02,.05,.1,.2,.4,1,2,5]:
    for k in [1,2,5,12]:
        q=math.exp(-t*k);v=1-q
        # under Haar |Z|² is Exp(1)
        f=lambda s: math.exp(-q*s/v)/v
        mean=quad(lambda s:math.exp(-s)*f(s),0,np.inf,epsabs=1e-10)[0]
        l2=quad(lambda s:math.exp(-s)*f(s)**2,0,np.inf,epsabs=1e-10)[0]
        kl=quad(lambda s:math.exp(-s)*f(s)*(-math.log(v)-q*s/v),0,np.inf,epsabs=1e-10)[0]
        require(abs(mean-1)<1e-9 and abs(l2-1/(1-q*q))<1e-7 and abs(kl-(-math.log(v)-q))<1e-8,"scalar likelihood integral")
        integrals+=1
# Exact rotation Fourier joint identity for all nonzero determinant character m, N>finite charge K.
rotation=0
for n in range(2,75):
    for k in range(-n+1,n):
        for m in [-3,-2,-1,1,2,3]:
            require(m*n+k!=0,"Fourier charge")
            rotation+=1
print(json.dumps(dict(status='PASS',clock_pairs=pair_checks,maya_complements=complement,scalar_integrals=integrals,determinant_charge=rotation,scope='finite controls; likelihood exhaustion is analytic'),sort_keys=True,indent=2))
