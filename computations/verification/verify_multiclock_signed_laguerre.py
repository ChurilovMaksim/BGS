#!/usr/bin/env python3
"""Exact finite multiclock signed multiplicity generating function; scoped arithmetic."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac, gcd
from collections import Counter, defaultdict
from random import Random
import json
Z=(Q(0),Q(0)); ONE=(Q(1),Q(0))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def scale(a,c):return(a[0]*c,a[1]*c)
def pw(a,n):
 out=ONE
 for _ in range(n):out=mul(out,a)
 return out
def require(c,msg):
 if not c:raise ArithmeticError(msg)
def direct(z,r):
 k=len(r); n=len(z[0]); shore=[]
 for words in product(*(list(product(range(n),repeat=t)) for t in r)):
  cnt=[Counter(w) for w in words]; a=ONE
  for i,w in enumerate(words):
   for j in w:a=mul(a,z[i][j])
  shore.append((cnt,a))
 out=defaultdict(lambda:Z)
 for a,v in shore:
  for b,w in shore:
   j=tuple(sum(min(a[i][g],b[i][g]) for g in range(n)) for i in range(k))
   h=sum(min(sum(a[i][g] for i in range(k)),sum(b[i][g] for i in range(k))) for g in range(n))-sum(j)
   require(h>=0,'nonnegative extra cross count')
   out[(j,h)]=add(out[(j,h)],mul(v,conj(w)))
 return dict(out),len(shore)**2
def generating(z,r):
 k=len(r);n=len(z[0]); zero=(0,)*k
 out={ (zero,zero,zero,0):ONE }
 choices=list(product(*(range(t+1) for t in r)))
 for g in range(n):
  terms=[]
  for a in choices:
   for b in choices:
    j=tuple(min(x,y) for x,y in zip(a,b)); h=min(sum(a),sum(b))-sum(j); v=ONE
    for i in range(k):
     v=mul(v,scale(mul(pw(z[i][g],a[i]),pw(conj(z[i][g]),b[i])),Q(1,fac(a[i])*fac(b[i]))))
    if v!=Z:terms.append((a,b,j,h,v))
  nxt=defaultdict(lambda:Z)
  for (p,q,j,h),v in out.items():
   for a,b,jj,hh,w in terms:
    npa=tuple(x+y for x,y in zip(p,a));npb=tuple(x+y for x,y in zip(q,b))
    if any(npa[i]>r[i] or npb[i]>r[i] for i in range(k)):continue
    nd=(npa,npb,tuple(x+y for x,y in zip(j,jj)),h+hh)
    nxt[nd]=add(nxt[nd],mul(v,w))
  out=nxt
 factor=1
 for t in r:factor*=fac(t)**2
 return {(j,h):scale(v,factor) for (a,b,j,h),v in out.items() if a==tuple(r) and b==tuple(r)}
rng=Random(283709);pairs=coeff=0
for k,r,n in [(2,(1,1),3),(2,(1,2),3),(2,(2,2),3),(3,(1,1,1),3),(2,(1,1),4)]:
 for trial in range(5):
  z=[[(Q(rng.randrange(-2,3)),Q(rng.randrange(-2,3))) for _ in range(n)] for _ in range(k)]
  a,p=direct(z,r);b=generating(z,r);pairs+=p
  for key in set(a)|set(b):
   require(a.get(key,Z)==b.get(key,Z),'exact multi-marker exponential coefficient')
   require(a.get(key,Z)[1]==0,'global shore-exchanged stratum real')
   coeff+=1
# One true common orbit with different clock support: cross count need not vanish.
z=[[(Q(1),Q(0)),(Q(0),Q(0))],[(Q(1),Q(0)),(Q(0),Q(0))]]
# Different choices can yield cross count when one label is shared and the second label enables a swap.
z=[[(Q(1),Q(0)),(Q(1),Q(0))],[(Q(1),Q(0)),(Q(1),Q(0))]]
d,_=direct(z,(1,1));require(d.get(((0,0),2),Z)==(Q(2),Q(0)),'cross-only genuine label swap control')
# Completely disjoint orbit supports yield no h>0 even for coherent signed weights.
z=[[(Q(1),Q(1)),(Q(-1),Q(0)),Z,Z],[Z,Z,(Q(0),Q(1)),(Q(2),Q(0))]]
d,_=direct(z,(2,2));require(all(h==0 or v==Z for (j,h),v in d.items()),'cross labels disjoint negative')
# Optimized real part inequality exact on rational square-root scales.
squares=0
for a,b in product([Q(0),Q(1,4),Q(1),Q(3,2),Q(7)],repeat=2):
 for c,d in product([Q(i,8) for i in range(-8,9)],repeat=2):
  lhs=a*a-2*a*a*c*c+2*a*b*c*d
  rhs=a*a+b*b/2
  require(rhs-lhs==2*(a*c-b*d/2)**2+b*b*(1-d*d)/2 and lhs<=rhs,'complete square')
  squares+=1
gcdcases=0
for N in range(2,80):
 for a in range(N+1,2*N):
  for b in range(N+1,a):
   g=gcd(a,b);require(2*g<=min(a,b),'proper gcd of distinct Heisenberg clocks')
   gcdcases+=1
print(json.dumps(dict(status='PASS',scope='finite exact coefficients and square/gcd kernels',ordered_tuple_pairs=pairs,polynomial_coefficients=coeff,completed_square_cases=squares,gcd_cases=gcdcases,negative_controls=2),sort_keys=True))
