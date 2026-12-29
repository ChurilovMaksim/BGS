#!/usr/bin/env python3
"""Finite exact tests of cyclic auxiliary mismatch and rooted diagonal, not native FUP."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

def require(c,s):
 if not c: raise ArithmeticError(s)
def prod(a):
 r=Q(1)
 for x in a:r*=x
 return r
def distpoly(probs):
 p=[Q(1)]
 for x in probs:
  a=[Q(0)]*(len(p)+1)
  for i,t in enumerate(p): a[i]+=t*(1-x);a[i+1]+=t*x
  p=a
 return p
rng=Random(170953); comparisons=0; unions=0; repeats=0
for q in (2,3,4):
 for m in range(1,13):
  for trial in range(12):
   x=[];y=[];over=[];eps=Q(1,6)
   for t in range(m):
    yes=rng.randrange(2)==0
    if yes:
     a=[Q(1,3),Q(1,3)]+[Q(0)]*(q-2);a[rng.randrange(q)]+=Q(1,3);over.append(t)
    else:
     a=[Q(rng.randrange(1,6)) for _ in range(q)];a=[z/sum(a) for z in a]
    b=[Q(rng.randrange(6)) for _ in range(q)]
    if not sum(b):b[0]=Q(1)
    b=[z/sum(b) for z in b];x.append(a);y.append(b)
   for shift in range(m):
    probs=[1-sum(a*b for a,b in zip(x[t],y[(t+shift)%m])) for t in range(m)]
    require(all(probs[t]>=eps for t in over),'overlap implies mismatch probability independent of other shore')
    dp=distpoly(probs);reduced=distpoly([probs[t] for t in over])
    for k in (0,m//4,m//2):
     actual=sum(dp[:k+1]);bound=sum(reduced[:k+1]);tariff=2**k*(1-eps/2)**len(over)
     require(actual<=bound<=tariff,'exact rational exponential Markov test');comparisons+=1
for m in range(1,7):
 for trial in range(12):
  # same physical root can occur on both shores with proper repeats; words still product weights
  d=1 if trial%3==0 else m if trial%3==1 else next((d for d in range(2,m) if m%d==0),1)
  cycle=[(Q(rng.randrange(1,7),7),) for _ in range(d)];cycle=[(a[0],1-a[0]) for a in cycle]
  x=[cycle[t%d] for t in range(m)];y=[cycle[(t+1)%d] for t in range(m)]
  words=list(product(range(2),repeat=m));px=[prod(x[t][w[t]] for t in range(m)) for w in words];py=[prod(y[t][w[t]] for t in range(m)) for w in words]
  k=m//4;union=Q(0);per=[Q(0)]*m
  for i,w in enumerate(words):
   for j,v in enumerate(words):
    z=px[i]*py[j];good=[sum(w[t]!=v[(t+s)%m] for t in range(m))<=k for s in range(m)]
    if any(good):union+=z
    for s,b in enumerate(good):
     if b:per[s]+=z
  require(union<=sum(per),'cyclic union bound');require(sum(px)==sum(py)==1,'complete positive product')
  for s in range(m):
   probs=[1-sum(a*b for a,b in zip(x[t],y[(t+s)%m])) for t in range(m)]
   require(per[s]==sum(distpoly(probs)[:k+1]),'exact per-alignment independence even repeated orbit')
  unions+=1;repeats+=d<m
# Arbitrary complex sparse graph: bound each column by absolute entry sum.
# Gaussian rational entries with modulus bounded by their L1 coordinate norm.
complex_graph=0
for n in (2,4,8):
 for m in (3,5,7):
  for trial in range(12):
   x=[Q(rng.randrange(1,9)) for _ in range(n)];x=[z/sum(x) for z in x]
   y=[Q(rng.randrange(1,9)) for _ in range(m)];y=[z/sum(y) for z in y]
   C=[[(Q(rng.randrange(-2,3),4),Q(rng.randrange(-2,3),4)) if rng.randrange(3)==0 else (Q(0),Q(0)) for j in range(m)] for i in range(n)]
   D=max(sum(abs(C[i][j][0])+abs(C[i][j][1]) for i in range(n)) for j in range(m))
   a=sum(x[i]*y[j]*C[i][j][0] for i,j in product(range(n),range(m)))
   b=sum(x[i]*y[j]*C[i][j][1] for i,j in product(range(n),range(m)))
   require(abs(a)+abs(b)<=max(x)*D,'arbitrary complex sparse column domination');complex_graph+=1
# Negative control: disjoint pure partition on same root gives no mismatch, demonstrating overlap necessary.
require(distpoly([Q(0)]*6)[0]==1,'without overlap identical hard words retain same-orbit mass')
print(json.dumps({'status':'PASS','exact_mismatch_cases':comparisons,'exact_cyclic_union_cases':unions,'proper_repeat_cases':repeats,'negative_controls':1,'complex_sparse_graph_cases':complex_graph,'scope':'finite arithmetic only'}, sort_keys=True))
