#!/usr/bin/env python3
"""Finite exact budget and diagonal-symbol product residual controls."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from itertools import product
from math import comb,factorial
from random import Random
import json
def req(b,s):
 if not b:raise ArithmeticError(s)
rng=Random(882904); budgets=0
for k in range(1,18):
 for _ in range(1000):
  r=[rng.randrange(1,1000) for i in range(k)]
  R=sum(r); theta=Q(7,4); cap=Q(3,2)*R
  x=[Q(rng.randrange(0,40),20)*a for a in r]
  factor=min(Q(1),cap/sum(x)) if sum(x)>0 else Q(1)
  x=[v*factor for v in x]
  bad=sum(a for a,v in zip(r,x) if v>theta*a)
  good=R-bad
  req(sum(x)<=cap and theta*bad<=cap and good>=R-cap/theta,'aggregate good degree budget')
  M=rng.randrange(0,300)
  dropped=sum(a for a,v in zip(r,x) if v<=theta*a and a<M)
  req(dropped<=k*M and good-dropped>=R-cap/theta-k*M,'small-order removal')
  budgets+=1
def lag(n,x):return sum(Q(comb(n,k)*(-1)**k,factorial(k))*x**k for k in range(n+1))
pairs=0
for r1,r2 in product(range(1,9),repeat=2):
 for x1,x2 in [(Q(0),Q(1)),(Q(1),Q(3)),(Q(2,3),Q(1,4)),(Q(13),Q(25,2))]:
  p1=[comb(r1,q)*(-1)**q*lag(q,x1) for q in range(r1+1)]
  p2=[comb(r2,q)*(-1)**q*lag(q,x2) for q in range(r2+1)]
  H1=sum(abs(v) for v in p1);H2=sum(abs(v) for v in p2)
  exact=Q(x1**r1,factorial(r1))*Q(x2**r2,factorial(r2))
  req(sum(v*w for v,w in product(p1,p2))==exact,'exact signed residual product')
  req(exact/(H1*H2)==(sum(p1)/H1)*(sum(p2)/H2)<=1,'residual ratio factorization and triangle')
  pairs+=1
# One bad clock need not be the largest-degree clock; count weighting cannot be replaced by number of clocks.
r=[1000,1,1];x=[Q(1900),Q(0),Q(0)]
req(sum(a for a,v in zip(r,x) if v>Q(7,4)*a)==1000,'bad-degree versus bad-clock-count negative')
print(json.dumps(dict(status='PASS',scope='finite budget and residual product kernels',degree_budgets=budgets,normalizations=pairs,negative_controls=1),sort_keys=True))
