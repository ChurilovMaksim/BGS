#!/usr/bin/env python3
"""Exact finite variation/tag and Laguerre product normalizations."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
from random import Random
import json
def req(b,s):
 if not b:raise ArithmeticError(s)
def lag(n,x):return sum(Q(comb(n,k)*(-1)**k,factorial(k))*x**k for k in range(n+1))
def plus(x):return max(x,Q(0))
tag=0
for a,b in product([Q(i,3) for i in range(-18,19)],repeat=2):
 req(abs(plus(a)-plus(b))+abs(plus(-a)-plus(-b))==abs(a-b),'sign-tag isometry');tag+=1
mode=0
for r in range(1,1800):
 n=r//2
 req(2*(r+1)*min(comb(r,n),comb(r,n+1))>=2**r,'adjacent middle-binomial lower');mode+=1
pchecks=norms=0
for r1,r2 in product(range(1,9),repeat=2):
 for x1,x2 in [(Q(0),Q(1)),(Q(1,2),Q(3)),(Q(13),Q(1,3))]:
  p1=[comb(r1,q)*(-1)**q*lag(q,x1) for q in range(r1+1)]
  p2=[comb(r2,q)*(-1)**q*lag(q,x2) for q in range(r2+1)]
  a=sum(abs(v) for v in p1);b=sum(abs(v) for v in p2)
  p=[u*v for u,v in product(p1,p2)]
  req(sum(abs(v) for v in p)==a*b,'exact product l1 norm')
  for (u,v),w in zip(product(p1,p2),p):
   req(abs(w)/(a*b)==abs(u)/a*abs(v)/b,'normalized independent variation product')
   req((w>=0)==((u>=0)==(v>=0)) or w==0,'product sign')
   pchecks+=1
  norms+=1
rng=Random(464817);pert=0
for _ in range(1000):
 p=[Q(rng.randrange(-10,11),7) for _ in range(8)]
 if not any(p):continue
 d=[v+Q(rng.randrange(-2,3),100) for v in p]
 a=sum(abs(v) for v in p);b=sum(abs(v) for v in d)
 e=sum(abs(v-w) for v,w in zip(p,d))
 req(b>0 and sum(abs(v/b-w/a) for v,w in zip(d,p))<=2*e/a,'signed normalization l1')
 req(sum(abs(plus(v)/b-plus(w)/a)+abs(plus(-v)/b-plus(-w)/a) for v,w in zip(d,p))<=2*e/a,'tagged normalization')
 pert+=1
# Exact example: signed subtotal variation is not underlying sum of absolute masses.
req(abs(Q(7)-Q(7))==0 and abs(Q(7))+abs(Q(-7))==14,'positive-path versus signed-layer variation control')
print(json.dumps(dict(status='PASS',scope='finite exact variation and normalization kernels',sign_tag_pairs=tag,binomial_modes=mode,product_coefficients=pchecks,product_norms=norms,normalized_perturbations=pert,negative_controls=1),sort_keys=True))
