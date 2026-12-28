#!/usr/bin/env python3
"""Cone contour exact identities and finite envelope/variation numerical checks."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from itertools import product
from math import comb,log,sqrt
import mpmath as mp
import json
def req(b,s):
 if not b:raise ArithmeticError(s)
cone=0
for q in range(1,21):
 for rho in [Q(i,16) for i in range(1,16)]:
  p=q*rho;x=(p+q)**2/p
  req(x>4*q,'frozen radius')
  for y in [Q(i,40) for i in range(41)]:
   lhs=p-2*p*y*y+2*(p+q)*y
   rhs=p+2*q
   req(rhs-lhs==2*(1-y)*(q-p*y) and lhs<=rhs,'frozen contour maximum')
   cone+=1
# Exact stationary envelope in x>=2r: use rational theta and saddle relation.
stationary=0
for r in range(3,80):
 for q in range((r+1)//2,r):
  rho=Q(r-q,q)
  if rho>=1:continue
  x=q*(1+rho)**2/rho
  req(x==Q(r*r,r-q) and x/r>2 and Q(q,r)==1-Q(r,x),'positive maximum saddle')
  stationary+=1
mp.mp.dps=75
numeric=0;worst=mp.mpf(0)
for r in (1,2,4,8,16,24,40,64,100):
 for xi in [mp.mpf(0),mp.mpf('0.01'),mp.mpf('0.4'),mp.mpf('1'),mp.mpf('1.9'),mp.mpf('1.99'),mp.mpf('2'),mp.mpf('2.01'),mp.mpf('3'),mp.mpf('4'),mp.mpf('9')]:
  x=xi*r; E=mp.mpf(0);H=mp.mpf(0)
  V0=mp.mpf(1);V1=x-1
  for q in range(r+1):
   if q==0:V=V0
   elif q==1:V=V1
   else:
    V=((x-2*(q-1)-1)*V1-(q-1)*V0)/q
    V0,V1=V1,V
   H+=comb(r,q)*abs(V)
   if q==0:b=mp.mpf(0)
   elif x<=4*q:b=x/2
   else:
    u=x/q-2;rho=2/(u+mp.sqrt(u*u-4));b=q*(1+rho-mp.log(rho))
   E+=comb(r,q)*mp.exp(b)
  residual=x**r/mp.factorial(r)
  req(H>=residual*(1-mp.mpf('1e-60')),'exact residual triangle control')
  maxE=(r+1)*(mp.mpf(2)**r*mp.exp(x/2) if x<=2*r else mp.exp(r)*(x/r)**r)
  req(E<=maxE*(1+mp.mpf('1e-60')),'envelope extremum bound')
  req(mp.log(E/H)<=10*mp.sqrt(r)+10*mp.log(r+2),'finite envelope ratio check; not analytic proof')
  worst=max(worst,mp.log(E/H)/mp.sqrt(r));numeric+=1
# A non-adapted contour at p=q loses large exponent in frozen regime.
q=mp.mpf(10);x=mp.mpf(500);u=x/q-2;rho=2/(u+mp.sqrt(u*u-4))
req(x/2-q*(1+rho-mp.log(rho))>100,'nonadapted oscillatory bound is too large frozen negative')
print(json.dumps(dict(status='PASS',scope='finite contour arithmetic and numerical scalar envelopes',exact_frozen_cone_cases=cone,exact_stationary_cells=stationary,numeric_envelopes=numeric,max_observed_log_ratio_over_sqrt_r=float(worst),negative_controls=1),sort_keys=True))
