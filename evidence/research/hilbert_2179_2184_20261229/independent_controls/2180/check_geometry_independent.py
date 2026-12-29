#!/usr/bin/env python3
"""Independent finite controls for a frozen text; not a substitute for DDZ or microlocal proof."""
from fractions import Fraction as Q
from math import gcd,pi,cos,sin,log,hypot
from cmath import exp
import json
if not __debug__: raise RuntimeError("Run without -O.")
def check(b):
    if not b: raise ArithmeticError("independent test failed")
S=(0,1,-1,6,-6,7,-7,8,-8)
# Rebuild Fourier coefficients from the Laurent convolution of (1+cos7q)(1-cos q).
poly={}
for i,a in [(0,Q(1)),(7,Q(1,2)),(-7,Q(1,2))]:
    for j,b in [(0,Q(1)),(1,-Q(1,2)),(-1,-Q(1,2))]:
        poly[i+j]=poly.get(i+j,Q())+a*b/200
check(set(poly)==set(S))
a,b=(-3,4),(-1,0); adj=((3,-2),(-4,3))
check(tuple(-v[0] for v in adj)==a and tuple(-3*v[0]-4*v[1] for v in adj)==b)
nc=0
for K in range(9,1024,2):
    r=7 if K==9 else 1
    for v in [0,r,-r]:
        key=lambda x,y: ((-3*x+4*y)%K,(-x)%K)
        candidates=[(x,y) for x in (-1,1) for y in S if key(x,y)==key(1,v)]
        check(candidates==[(1,v)] and abs(poly[v])>=Q(1,400))
        check(K//gcd(K,-3+4*v)>=3 and K//gcd(K,-1)>=3)
        nc+=1
check(sum(1 for t in S if t%9==1)==2)
check((-3+4)%7==1 and (-3-4)%7==0)
errors=[]; st=0
def e(x):return exp(2j*pi*x)
for K in (9,11,15,21,41):
  for v in [0,(7 if K==9 else 1),(-7 if K==9 else -1)]:
    xs=[(u,w) for u in range(K) for w in range(K)]
    A=lambda x,y:-3*x+4*y
    B=lambda x,y:-x
    t=max(range(K),key=lambda n:abs(e(-A(1,v)*n/K)-1))
    s=max(range(K),key=lambda n:abs(e(-B(1,v)*n/K)-1))
    def h(x,y):
        return poly[y]*(e(-x*.313))* (e(-t*A(x,y)/K)-1)*(1-e(-s*B(x,y)/K))
    for phase in (0.,.77,pi/2):
      weights=[(exp(1j*phase)*e((A(1,v)*u+B(1,v)*w)/K)/h(1,v)).real for u,w in xs]
      check(max(abs(t) for t in weights)<=400/3+1e-12)
      for x in (-1,1):
       for y in S:
        ans=sum(o*e(-(A(x,y)*u+B(x,y)*w)/K) for (u,w),o in zip(xs,weights))*h(x,y)/K**2
        expected=.5*exp(1j*phase) if (x,y)==(1,v) else (.5*exp(-1j*phase) if (x,y)==(-1,-v) else 0)
        err=abs(ans-expected); errors.append(err);check(err<2e-13);st+=1
# Exact conservative compilation/constants, independent floor and log margin.
check(10**9*(8*134)**2 < 2*10**15 and 19*8*10000 <2*10**6)
small=Q(1,2*10**32);big=Q(1,10**32); tau=Q(1,10**80)
check(2*10**6*tau<=10**15*small**2)
t=Q(3,1000); nerror=3*10**15*big*t
check(16*nerror*(1+80000*t)<Q(1,10**12))
drift=Q(1,100**2*16)-Q(3,100**4)-Q(3,10**9)
check(drift>Q(1,10**6))
minimum=1
for angle_idx in range(41):
 for phi_idx in range(47):
    value=0
    for theta in (0,pi/3,-pi/3):
       c=cos(2*pi*angle_idx/41-theta);s=sin(2*pi*angle_idx/41-theta)
       for ph in (0,pi/2):
        for sign in (-1,1):
          # Each leg may see a different phase; quadrature cancellation still uniform.
          t=sign*.01*cos(2*pi*phi_idx/47+theta*1.3+ph)
          value+=log(hypot(c,s+t*c))/12
    check(value>float(drift));minimum=min(minimum,value)
print(json.dumps(dict(singleton_and_modulus_targets=nc,conjugated_fourier_coefficients=st,worst_fourier_error=max(errors),direction_phase_checks=41*47,minimum_sampled_drift=minimum,exact_lower_drift=str(drift),unit_normalizations="native phase and quarter-turn recomputed"),sort_keys=True,indent=2))
