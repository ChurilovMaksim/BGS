"""Audit controls: exact collision graph, hard tilts, and closed Vandermonde saddle probes."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product,combinations
from math import factorial as fc,comb,prod
from collections import Counter
import mpmath as mp
C=Counter()
for n in (2,3,4):
 q=[Q(i+1,n*(n+1)//2) for i in range(n)]
 for r in range(2,7):
  p0=p1=rep2=w=Q(0)
  for labels in product(range(n),repeat=r):
   p=prod(q[x] for x in labels);a=Counter(labels);Y=sum(comb(k,2) for k in a.values())
   p0+=p*(Y==0);p1+=p*(Y==1);rep2+=p*Y*(Y-1);w+=p/prod(fc(v) for v in a.values())
   if Y<2:assert prod(fc(v) for v in a.values())==(1 if Y==0 else 2)
   C['iid_tuple_hard_tilt_and_collision_witness']+=1
  # Only ordered disjoint/overlapping pairs; each triple has 6 overlapping orders.
  q2=sum(x*x for x in q);q3=sum(x**3 for x in q)
  assert rep2==6*comb(r,4)*q2**2+6*comb(r,3)*q3
  assert p0+p1/2<=w<=p0+p1/2+1-p0-p1
  C['exact_second_factorial_collision_moment_and_tilt_bracket']+=1
# Exact two-orbit closed Vandermonde hard sum; unbalanced orbits can have same count but different local mass.
for r in range(1,111):
 assert sum(comb(r,k)**2 for k in range(r+1))==comb(2*r,r)
 C['two_label_exact_saddle_numerator']+=1
# Quantitative control in nondilute extreme orders. Compare true point mass at its
# exact saddle from Vandermonde with the claimed local Gaussian over a 24-decade range.
mp.mp.dps=145
for r in (16,63,128,1000,10**5,10**10,10**16,10**24):
 def am(x):return x*mp.besseli(1,2*x)/mp.besseli(0,2*x)
 lo=mp.mpf(r)/2;hi=lo+1
 assert am(lo)<mp.mpf(r)/2<am(hi)
 for j in range(156):
  x=(lo+hi)/2
  if am(x)>mp.mpf(r)/2:hi=x
  else:lo=x
 x=(lo+hi)/2;a=am(x); v=x*x; b=v-a*a;V=2*b;assert mp.mpf(r)/2<V<r
 k3=2*(v-2*a*b);k4=2*(v-2*b*b-2*a*(k3/2))
 # M = 2^{-r} binom(2r,r), t=2v and P(T=r)=M*t^r/(r!)²/F(v)².
 logr=mp.loggamma(2*r+1)-4*mp.loggamma(r+1)+r*mp.log(v)-2*mp.log(mp.besseli(0,2*x))+mp.log(2*mp.pi*V)/2
 ratio=mp.exp(logr);assert abs(ratio-1)<1/mp.mpf(r)
 corr=k4/(8*V**2)-5*k3**2/(24*V**3)
 assert abs(ratio-1-corr)<1/mp.mpf(r)**2
 C['24_decades_closed_unrestricted_saddle']+=1
 print('saddle r',r,'r*(relative correction)',mp.nstr(r*(ratio-1),12))
print(dict(C))
