#!/usr/bin/env python3
"""True-in-input scalar controls, not numerical evidence for asymptotic trace laws."""
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil,comb,factorial
from itertools import product
from random import Random
import json
if not __debug__:raise RuntimeError('optimized Python prohibited')
def req(ok,s):
    if not ok:raise ArithmeticError(s)
@lru_cache(None)
def expbox(x):
    if x<0:
        l,h=expbox(-x);return 1/h,1/l
    m=ceil(3*x)+35;a=Q(1);ss=a
    for j in range(1,m+1):a*=x/j;ss+=a
    return ss,ss+(a*x/(m+1))/(1-x/(m+2))
def HJ(r,x):
    seq=[Q(1),x-1]
    for j in range(1,r):seq.append(((x-2*j-1)*seq[-1]-j*seq[-2])/(j+1))
    v=[s*comb(r,j) for j,s in enumerate(seq)]
    J=x**r/factorial(r);req(sum(v)==J,'signed algebraic residual')
    return sum(map(abs,v)),J
cases=0;twisted=0;zeros=0;clocks=[]
for r in list(range(1,21))+[24,32,49,64]:
    for xi in [Q(0), Q(1,10**18), Q(1,2), Q(2,3), Q(1),Q(4,3),Q(3,2),2-Q(1,r**2+1),Q(2),2+Q(1,r**2+1),Q(3),Q(4),Q(11),Q(10**12)]:
        x=xi*r;H,J=HJ(r,x)
        if not x:
            req(H==2**r and J==0,'zero exact residual');zeros+=1;continue
        if xi<2:
            l,h=expbox(r-x/2)
            v=H*factorial(r)/((2*r)**r)
            l,h=v*l,v*h
        else:l=h=H/J
        D=1000*(1+r)**3
        req(l*D>=1 and h<=D,'scalar action ratio within polynomial corridor')
        clocks.append((r,x,H,J,l,h,D));cases+=1
rng=Random(20261229);bary=0
for _ in range(1200):
    c=rng.choices(clocks,k=rng.randint(1,6))
    # Independent budgets per clock; lower and upper factors combine, not additive residual tolerances.
    lo=hi=Q(1);D=1;R=X=T=B=0
    for r,x,H,J,l,h,b in c:
        D*=b;lo*=l;hi*=h;R+=r;X+=x;d=max(0,2-x/r);T+=r*d;B+=r*d*d
    req(lo*D>=1 and hi<=D,'joint polynomial corridor');twisted+=1
    req(max(0,2*R-X)**2<=T*T<=R*B,'weighted quadratic Jensen clipping');bary+=1
# Clipping after pooling loses heterogeneity; replacing ideal H by signed J fails at zeros.
req((max(0,2-Q(1))**2+max(0,2-Q(3))**2)>2*max(0,2-Q(1+3,2))**2,'heterogeneous negative')
req(HJ(3,Q(0))==(8,0),'cannot divide by zero physical factor')
print(json.dumps(dict(status='PASS',scope='finite rational controls; no native asymptotic inferred',scalar_cases=cases,zero_cases=zeros,multiclock_product=twisted,weighted_deficit=bary,negative_controls=2),sort_keys=True))
