#!/usr/bin/env python3
"""Finite exact scalar/feature Lagrange contraction checks for linear 4-atom inverse."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product

def mul(p,q):
 r=[Q(0)]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):r[i+j]+=a*b
 return r
def val(p,x):return sum(c*x**i for i,c in enumerate(p))
def lagrange(x,j):
 p=[Q(1)];d=Q(1)
 for i,t in enumerate(x):
  if i!=j:p=mul(p,[-t,Q(1)]);d*=x[j]-t
 return[z/d for z in p]
def run():
 y=[Q(-3,4),Q(-1,4),Q(1,4),Q(3,4)];a=Q(1,2)
 P=[lagrange(y,j) for j in range(4)]
 for j,p in enumerate(P):
  assert all(val(p,t)==(i==j) for i,t in enumerate(y))
  assert sum(abs(c) for c in p)<=8/a**3
 # synthetic 2D atoms Y,Z; projection is their first coordinate.
 Y=[(x,Q(i-2,8)) for i,x in enumerate(y)]
 n=0
 for perturb in product((-1,0,1),repeat=4):
  Z=[(x+Q(t,100),b-Q(t,80)) for (x,b),t in zip(Y,perturb)]
  def moments(X):return [[sum(x**k*v for x,v in X),sum(x**(k+1) for x,v in X)] for k in range(4)]
  my,mz=moments(Y),moments(Z)
  for j,p in enumerate(P):
   # Mixed feature contraction exactly reproduces the Lagrange weighted vector sum.
   R=[sum(p[k]*(mz[k][i]-my[k][i]) for k in range(4)) for i in [1,0]]
   direct=[sum(val(p,x)*v for x,v in ((z[0],z[i]) for z in Z))-Y[j][i] for i in [0,1]]
   assert R==direct
   # Candidate difference = mixed moment contraction + interpolation consistency error.
   corr=[sum((Q(i==j)-val(p,z[0]))*z[t] for i,z in enumerate(Z)) for t in (0,1)]
   assert all(R[t]+corr[t]==Z[j][t]-Y[j][t] for t in (0,1))
   n+=1
 assert 96*147*Q(4,3)**3+32<35000
 return n
if __name__=='__main__':print('exact finite Lagrange mixed-vector identities and scalar constants:',run())
