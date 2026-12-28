#!/usr/bin/env python3
"""Finite exact Gaussian-rational orbit multiplicity and signed Laguerre kernels."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from itertools import product
from math import factorial as f, comb
from collections import Counter, defaultdict
from random import Random
import json
Z=(Q(0),Q(0)); ONE=(Q(1),Q(0))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def scale(x,a):return (x[0]*a,x[1]*a)
def pw(x,n):
 out=ONE
 for _ in range(n):out=mul(out,x)
 return out
def require(x,msg):
 if not x:raise ArithmeticError(msg)
def coeff_product(z,r):
 out={(0,0,0):ONE}
 for w in z:
  nxt=defaultdict(lambda:Z)
  for (p,q,j),a in out.items():
   for b in range(r-p+1):
    for c in range(r-q+1):
     v=scale(mul(pw(w,b),pw(conj(w),c)),Q(1,f(b)*f(c)))
     k=p+b,q+c,j+min(b,c)
     nxt[k]=add(nxt[k],mul(a,v))
  out=nxt
 return [scale(out[r,r,j],f(r)**2) for j in range(r+1)]
def enumerated(z,r):
 out=[Z]*(r+1); words=[]
 for a in product(range(len(z)),repeat=r):
  wa=ONE
  for i in a:wa=mul(wa,z[i])
  words.append((Counter(a),wa))
 for a,wa in words:
  for b,wb in words:
   j=sum(min(v,b[i]) for i,v in a.items())
   out[j]=add(out[j],mul(wa,conj(wb)))
 return out,len(words)**2
rng=Random(912661); tuples=poly=lag=0
for n in (1,2,3,4):
 for r in range(1,5):
  for _ in range(4):
   z=[(Q(rng.randrange(-2,3)),Q(rng.randrange(-2,3))) for __ in range(n)]
   direct,k=enumerated(z,r);tuples+=k;p=coeff_product(z,r)
   require(direct==p,"exact once-counted multiplicity coefficients")
   require(all(v[1]==0 for v in p),"strata are real by shore exchange")
   s=Z
   for w in z:s=add(s,w)
   total=Z
   for w in p:total=add(total,w)
   require(total==pw(mul(s,conj(s)),r),"unmarked moment")
   poly+=r+1
for r in range(0,30):
 for j in range(r+1):
  for x in [Q(0),Q(1,3),Q(1),Q(13,5),Q(7)]:
   n=r-j
   lhs=Q(f(r),f(j))*sum(Q((-1)**l,f(l)*f(n-l)**2)*x**(n-l) for l in range(n+1))
   rhs=comb(r,j)*(-1)**n*sum(Q(comb(n,k)*(-1)**k,f(k))*x**k for k in range(n+1))
   require(lhs==rhs,"Laguerre coefficient identity")
   lag+=1
 for x in [Q(1,3),Q(7)]:
  rhs=sum(comb(r,j)*(-1)**(r-j)*sum(Q(comb(r-j,k)*(-1)**k,f(k))*x**k for k in range(r-j+1)) for j in range(r+1))
  require(rhs==x**r/f(r),"all exact layers sum to original normalized moment")
  lag+=1
# One label with r=2: counting match witnesses twice is wrong; t^min= t² only.
require(coeff_product([(Q(2),Q(1))],2)==[Z,Z,(Q(25),Q(0))],"repeated-label witness control")
require(coeff_product([(Q(1),Q(0)),(Q(-1),Q(0))],1)==[(Q(-2),Q(0)),(Q(2),Q(0))],"fully disjoint signed negative control")
print(json.dumps(dict(status='PASS',scope='exact finite coefficient kernels, no physical asymptotic',ordered_tuple_pairs=tuples,exact_polynomial_coefficients=poly,laguerre_identities=lag,negative_controls=2),sort_keys=True))
