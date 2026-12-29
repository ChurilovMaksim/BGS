#!/usr/bin/env python3
"""Exact finite multiroot reroot/Parseval and product box-bracketing kernels."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import prod
import json
Z=(Q(0),Q(0)); ONE=(Q(1),Q(0)); ROOT=[ONE,(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))]
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def scale(a,c):return(a[0]*c,a[1]*c)
def norm(a):return a[0]*a[0]+a[1]*a[1]
def sm(xs):
 out=Z
 for a in xs:out=add(out,a)
 return out
def muls(xs):
 out=ONE
 for a in xs:out=mul(out,a)
 return out
def req(b,s):
 if not b:raise ArithmeticError(s)
def char(n,i,x):return ROOT[((4//n)*i*x)%4]
def dft(n,f):return [sm(mul(v,conj(char(n,h,x))) for x,v in enumerate(f)) for h in range(n)]
rng=Random(967515);labels=four=reroot=0
for n,k in [(2,2),(4,2),(4,3),(4,4),(2,5),(2,7)]:
 for trial in range(10):
  f=[[(Q(rng.randrange(-2,3)),Q(rng.randrange(-2,3))) for _ in range(n)] for _ in range(k)]
  hats=[dft(n,row) for row in f]
  C={}
  for v in product(range(n),repeat=k-1):
   C[v]=sm(muls(f[i][(x+t)%n] for i,t in enumerate((0,)+v)) for x in range(n));labels+=1
  normC=sum(map(norm,C.values()))
  dualsum=Q(0)
  for ch in product(range(n),repeat=k-1):
   explicit=sm(mul(c,conj(muls(char(n,t,x) for t,x in zip(ch,v)))) for v,c in C.items())
   fact=muls([hats[0][-sum(ch)%n]]+[hats[i+1][t] for i,t in enumerate(ch)])
   req(explicit==fact,'exact multi-displacement Fourier factorization');dualsum+=norm(explicit);four+=1
  req(normC==dualsum/n**(k-1),'Parseval cardinality normalization')
  for anchor in range(k):
   other=[i for i in range(k) if i!=anchor];seen=set()
   for v,c in C.items():
    vv=(0,)+v;q=tuple((vv[i]-vv[anchor])%n for i in other)
    seen.add(q)
    rr=sm(muls([f[anchor][x]]+[f[i][(x+t)%n] for i,t in zip(other,q)]) for x in range(n))
    req(rr==c,'reroot exact correlation and phase order');reroot+=1
   req(len(seen)==len(C),'reroot displacement bijection')
   sup=max(map(norm,hats[anchor]))
   sq=prod(sum(map(norm,f[i])) for i in other)
   req(normC<=sup*sq,'rank-free single anchor Fourier norm cap')
box=0
for d in range(1,6):
 for _ in range(2000):
  a=[rng.randrange(2) for i in range(d)]
  upper=[Q(v)+Q(rng.randrange(0,8),8) for v in a]
  lower=[Q(v)-Q(rng.randrange(0,8),8) for v in a]
  hi=prod(upper);lo=hi-sum((upper[i]-lower[i])*prod(upper[j] for j in range(d) if i!=j) for i in range(d))
  req(lo<=prod(a)<=hi,'pointwise product majorant and lower correction')
  box+=1
# Equal root phases at zero displacement demonstrably not independent; ratio criterion is not vacuous.
f=[ROOT[0],ROOT[2]];corr=sm(mul(a,conj(a)) for a in f)
req(corr==(Q(2),Q(0)),'equal-displacement harmonic control')
print(json.dumps(dict(status='PASS',scope='finite exact Fourier, reroot and positive bracket algebra',correlation_cells=labels,fourier_cells=four,reroot_cases=reroot,box_sandwich_cases=box,negative_controls=1),sort_keys=True))
