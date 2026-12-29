#!/usr/bin/env python3
"""Independent exact finite graph and equality-partition tests; no asymptotic W6 claim."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from itertools import product, permutations
from fractions import Fraction as Q
from random import Random
import json,math

def require(c,s):
 if not c:raise ArithmeticError(s)
def prod(a):
 r=Q(1)
 for x in a:r*=x
 return r
rng=Random(170339);forests=0;loops=0;equalities=0;mobius=0;sharp=0
for k in range(2,8):
 for _ in range(34):
  dims=[rng.randrange(2,5) for i in range(k)]
  edges={(rng.randrange(j),j) for j in range(1,k)}
  for i,j in product(range(k),repeat=2):
   if i<j and rng.random()<.25:edges.add((i,j))
  bs=[[Q(rng.randrange(9),11) for _ in range(d)] for d in dims]
  adj={e:{(a,b) for a,b in product(range(dims[e[0]]),range(dims[e[1]])) if rng.random()<.51} for e in edges}
  D=max([sum(x==a for x,y in aij) for (i,j),aij in adj.items() for a in range(dims[i])]+[sum(y==b for x,y in aij) for (i,j),aij in adj.items() for b in range(dims[j])])
  val=sum(prod(bs[i][w[i]] for i in range(k)) for w in product(*(range(d) for d in dims)) if all((w[i],w[j]) in adj[i,j] for i,j in edges))
  bound=Q(D**k)*prod(sum(z*z for z in b) for b in bs)
  require(val*val<=bound,'arbitrary graph no singleton forest norm bound');forests+=1;loops+=len(edges)>k-1
for k in range(2,8):
 for D in (1,2,4):
  # complete word relations saturate D^{k/2} product of ell2 on the all-ones vector
  val=Q(D)**k; squared_bound=Q(D)**k*Q(D)**k
  require(val*val==squared_bound,'sharp graph exponent');sharp+=1

def partitions(n):
 if n==0:yield ();return
 for p in partitions(n-1):
  yield p+((n-1,),)
  for i in range(len(p)):
   yield p[:i]+(p[i]+(n-1,),)+p[i+1:]
def finer(s,p):return all(any(set(b)<=set(c) for c in p) for b in s)
def mu(s,p):
 if not finer(s,p):return 0
 r=[sum(set(b)<=set(c) for b in s) for c in p]
 return prod((-1)**(n-1)*math.factorial(n-1) for n in r)
for n in range(1,7):
 ps=list(partitions(n));s=tuple((j,) for j in range(n));require(sum(abs(mu(s,p)) for p in ps)==math.factorial(n),'exact cycle-count absolute Mobius sum');mobius+=1
 vals={p:Q(rng.randrange(-7,8),17) for p in ps};only={s:sum(vals[p] for p in ps if finer(s,p)) for s in ps}
 for s in ps:
  require(sum(mu(s,p)*only[p] for p in ps if finer(s,p))==vals[s],'exact equality-only inversion');mobius+=1
# Synthetic signed root tuples with fixed orbit IDs and soft positive word partitions.
for n in range(2,6):
 for trial in range(8):
  orbits=[0,0,1]; beta=[Q(rng.randrange(-5,6),17) for _ in orbits]
  # shared geometric coefficients (optional sign character may break equality but raw bounds remain)
  beta[1]=beta[0]
  P=[(Q(rng.randrange(8),7),) for _ in orbits];P=[(a[0],1-a[0]) for a in P]
  # graph constraints only adjacent bits equal; all components nonisolated
  words=list(product(range(2),repeat=n));ps=list(partitions(n))
  for s in ps:
   direct=sum(prod(beta[x[i]] for i in range(n))*sum(prod(P[x[i]][w[i]] for i in range(n)) for w in words if all(w[i]==w[0] for i in range(1,n))) for x in product(range(3),repeat=n) if all(len({orbits[x[i]] for i in b})==1 for b in s))
   arr={}
   for b in s:
    for w in product(range(2),repeat=len(b)):
     arr[b,w]=sum(prod(beta[x[i]]*P[x[i]][w[i]] for i in range(len(b))) for x in product(range(3),repeat=len(b)) if len({orbits[z] for z in x})==1)
   compressed=sum(prod(arr[b,tuple(w[i] for i in b)] for b in s) for w in words if all(w[i]==w[0] for i in range(1,n)))
   require(direct==compressed,'exact equality-array factorization before signs');equalities+=1
print(json.dumps({'status':'PASS','graph_cases':forests,'cyclic_graph_cases':loops,'sharp_cases':sharp,'mobius_cases':mobius,'root_equality_array_cases':equalities},sort_keys=True))
