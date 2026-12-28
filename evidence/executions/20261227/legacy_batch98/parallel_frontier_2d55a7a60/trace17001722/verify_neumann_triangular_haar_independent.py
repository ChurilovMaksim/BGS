#!/usr/bin/env python3
"""Independent exact triangular arc, scalar taper, and native detector margin checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter
from math import isqrt
p=41
def class_mass():
 cases=0
 for P in [5,205,8405]:
  for K in [1,3,7,P//3,P+9]:
   for D in [1,2,5,41,205,1681]:
    C=Counter(); points={}
    for h in range(-(P-1)//2,(P-1)//2+1):
     W=F(1) if h==0 else min(F(1),F(P,2*K*abs(h))**2)
     c=h%D;C[c]+=W;points.setdefault(c,[]).append(abs(h))
    assert all(v<=1+F(2*P,K*D) for v in C.values())
    for li in points.values():
     li=sorted(li)
     assert all(2*x>=i*D for i,x in enumerate(li[1:],1))
    cases+=len(C)
 return cases
def taper():
 tests=0
 for J in range(4,1001):
  a=[min(j,J-j) for j in range(J+1)]
  lhs=sum((a[j]-a[j-1])**2 for j in range(1,len(a)))
  rhs=sum(x*x for x in a)
  assert lhs*J*J<=64*rhs
  tests+=1
 return tests
def asymptotic_guards():
 # A convenient explicit purely arithmetic onset. Analytic F7 already holds all sufficiently large N.
 low=F(34,p**3)+F(51,10**8)
 assert low<F(5,10000)
 for n in range(24,151):
  N=p**n;K=isqrt(10**16*N)
  if K*K<10**16*N:K+=1
  assert K*K>=10**16*N and 2*K<5*N//p
  mix=F(8*N,K*K)+F(8*p*(1+16*n),5*K)
  assert mix<F(1,1000)**4
  delta=4-8*F(5,10000)-2*F(184,100)*(1+F(2*p**22,N))-4*F(1,1000)
  assert delta>F(30,100)
 # For all x≥0: (2.223+33.6x)/(1+34x) ≤ 2.223, the square bound <.05.
 assert F(2223,1000)**2*F(1,100)<F(5,100)
 assert F(336,10)<34*F(2223,1000)
 return float(low),float(delta)
if __name__=="__main__":
 print("triangular centered congruence-weight fixtures:",class_mass())
 print("all taper scalar inequalities J=4..1000:",taper())
 print("arithmetic margin fixtures n=24..150:",asymptotic_guards())

