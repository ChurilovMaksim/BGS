#!/usr/bin/env python3
"""Exact orbit-size variance calibration and radius guards; labeled harmonic numerics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import cos,sin,log,pi
R=Q(16001,16000);vartheta=Q(7999,8000)
assert R*vartheta<1 and 6*R**4<25 and R**6<5 and R**2*6<25
# Exact periodic counts for L. This calibrates the general counting identities
# at zero perturbation, NOT an assertion of action independence for the bare map.
tprev,t=2,6; primitive={}; states=0
for m in range(1,241):
    F=t-2
    proper=[d for d in primitive if m%d==0]
    primroot=F-sum(d*primitive[d] for d in proper)
    n,rem=divmod(primroot,m);assert rem==0 and n>=0
    primitive[m]=n
    D=Q(sum(d*d*primitive[d] for d in proper+[m]),F)
    varA=Q(n,F);varB=sum((Q(d,m)**2)*Q(primitive[d],F) for d in proper)
    assert Q(D,m*m)==varA+varB
    assert D/m-m*varA==m*varB
    assert varB<=Q(sum(d*primitive[d] for d in proper),F)
    assert abs(m*varA-1)<=Q(sum(d*primitive[d] for d in proper),F)
    if m==1: assert (D,varA,varB)==(1,1,0)
    if m==2: assert (D,varA,varB)==(Q(15,8),Q(7,16),Q(1,32))
    tprev,t=t,6*t-tprev;states+=1
print("exact radius and independent/repeat variance identities:",states,"clock rows")
# Verify the harmonic covariance estimate on chosen coalescing & fixed distances.
err=0.; cases=0
for M in (2,3,11,53,257,1000,5000):
    for d in [0.,1e-12,.0125,.5,1.3,pi]+[M**(-a) for a in (.1,.25,.5,.75,1,1.5,2)]:
        C=sum(complex(cos(m*d),sin(m*d))/m for m in range(1,M+1))
        pred=log(M) if d==0 else max(0.,log(min(M,1/d)))
        err=max(err,abs(C-pred));cases+=1
assert err<3
print("coalescing-angle complex harmonic checks:",cases,"largest observed absolute residual",round(err,6))
