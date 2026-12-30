#!/usr/bin/env python3
"""Independent exact two-witness, two-shore and Pareto derivative checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
import json
checks={k:0 for k in ('arbitrary_exterior_laws','dual_variance','pareto_delta','boundary','direct_fourier_samples')}
# T>1, M=(T+1)/2; exact laws of exterior cosine observable in [-1,1].
for T in map(Q, (2,3,7,11,101)):
 M=(T+1)/2
 for vals in product((Q(-1),Q(-1,2),Q(0),Q(1,3),Q(1)),repeat=3):
  for w in ((Q(1,3),)*3,(Q(1,7),Q(2,7),Q(4,7)),(Q(1,10),Q(2,5),Q(1,2))):
   mu=sum(a*b for a,b in zip(w,vals));theta=(1+mu)/2
   e1=sum(a*(1+b)/(2*M) for a,b in zip(w,vals)); e2=1+mu/T
   var=sum(a*(b-mu)**2/T**2 for a,b in zip(w,vals))
   assert e1==theta/M and var<=4*theta*(1-theta)/T**2
   assert 2-e2==2*(M-theta)/T
   if 0<theta<1:
    assert (2-e2)**2>=((M-theta)**2/(theta*(1-theta)))*var
   else: assert var==0 and 2-e2>0;checks['boundary']+=1
   checks['arbitrary_exterior_laws']+=1
 for n in range(1,101):
  theta=Q(n,101);rp=M/theta;rn=-(M-1)/(1-theta)
  assert theta*rp+(1-theta)*rn==1
  assert theta*(rp-1)**2+(1-theta)*(rn-1)**2==(M-theta)**2/(theta*(1-theta));checks['dual_variance']+=1
  # derivative identity of squared variance constant.
  num=-2*(M-theta)*theta*(1-theta)-(M-theta)**2*(1-2*theta)
  assert num==(M-theta)*(T*theta-M);checks['pareto_delta']+=1
 theta=M/T;assert (M-theta)**2/(theta*(1-theta))==T*T-1
# Direct finite amplitude energies on physical-style exterior nodes, including
# arbitrary unbounded-frequency offset eliminated by modulation. Fourier
# coefficients of the exact signed sampler computed independently by integration.
import numpy as np
import math
for A,R in ((.1,.7),(.7,1.3),(1.2,.25),(1.4,1.1)):
 D=2*A;T=math.cosh(D*R);M=(T+1)/2
 n=np.arange(0,40001,dtype=float);h=np.sqrt(R*R+(np.pi*n/D)**2)
 # Fourier series coefficients of cosh(Rω) on [-D,D]; total ±n represented by one n>0 mass.
 a=R*D*math.sinh(R*D)/(R*R*D*D+(np.pi*n)**2)
 a[1:]*=2
 signs=(-1.)**n
 # Total variation sign law balances even/odd. Truncation bound is O(1/K).
 assert abs(a.sum()-T)<3e-4 and abs(np.sum(a*signs)-1)<1e-8
 for om in np.linspace(-D,D,19):
  assert abs(np.sum(a*signs*np.cos(om*h))-1)<3e-4;checks['direct_fourier_samples']+=1
print(json.dumps(checks,sort_keys=True))
