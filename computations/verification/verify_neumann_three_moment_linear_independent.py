#!/usr/bin/env python3
"""Independent exact ideal parity orbit, rank-one sign and absorption guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as Q
from math import comb
H=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
def orbit(v):return {tuple(a*b for a,b in zip(v,h)) for h in H}
def inv(v):
 return (v[0],v[1]**2,v[2]**2,v[3]**2,v[1]*v[2]*v[3])
def orbit_and_metric():
 seen={};arr=list(product(range(-2,3),repeat=4))
 for v in arr:
  x=inv(v);o=min(orbit(v));assert x not in seen or seen[x]==o;seen[x]=o
 n=0
 # independent rational squared proof check for (6)
 V=list(product(range(-3,4),repeat=2))
 for a in V:
  A2=sum(x*x for x in a)
  if not A2:continue
  for b in V:
   B2=sum(x*x for x in b);u=abs(sum(x*y for x,y in zip(a,b)))
   dist2=A2+B2-2*u;tens2=A2*A2+B2*B2-2*u*u
   assert A2*dist2<=4*tens2;n+=1
 return len(arr),len(seen),n

def constants():
 kap=Q(1,1000);M=Q(10);L=10;C=7*L*L;tau=Q(1,10**80)
 ci=1+6/kap+M*(1+6*M*M/kap)/kap**3
 e_up=3*C*C*M*6*tau # sqrt32<6
 assert ci<7*10**15 and e_up< Q(9,10**73)
 assert 21*ci*M*M*e_up<Q(2,10**53)<Q(1,2)
 assert C*M*tau<=Q(1,2)
 for j in (1,2,3):assert (2**j-1)**2*2**j<=4**(2*j)
 # Actual raw complex hopping magnitude at (1,1) = sqrt(3²+4²)/(2*1000).
 assert Q(3**2+4**2,2000**2)==Q(1,400)**2
 return float(ci),float(e_up),float(21*ci*M*M*e_up)
if __name__=='__main__':
 print('parity orbit profiles / exact orbits / rank-one sign pairs:',orbit_and_metric())
 print('exact conservative inverse, remainder, absorption constants:',constants())
