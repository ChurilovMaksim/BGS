#!/usr/bin/env python3
"""Independent exact root and quotient Walsh Parseval, conditional forests and
two equivalence-poset inversion; not a computation of the canonical pin."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import prod
import json
def ck(q,m):
 if not q:raise ValueError(m)
def parts(xs):
 p=[]
 for x in xs:
  for i,s in enumerate(p):
   if s[0][1]==x[1]:p[i].append(x);break
  else:p.append([x])
 return tuple(sorted(tuple(sorted(a[0] for a in b)) for b in p))
def part(w):return parts(enumerate(w))
def allparts(k):return {part(v) for v in product(range(k),repeat=k)}
def coarsens(Q,P):return all(any(set(b)<=set(c) for c in Q) for b in P)
def mob(P,Q):
 from math import factorial
 if not coarsens(Q,P):return 0
 return prod((-1)**(z-1)*factorial(z-1) for c in Q if (z:=sum(set(b)<=set(c) for b in P))>0)
def parseval():
 cc=0
 for n in (2,4,8):
  for m in (1,2,3):
   words=list(product((0,1),repeat=m))
   P=[[prod((F((x+3*j)%7,7) if w[j] else 1-F((x+3*j)%7,7)) for j in range(m)) for w in words] for x in range(n)]
   b=[F((x+1)*(-1)**x,n) for x in range(n)]
   for Q in (v for v in (1,2,4,8) if v<=n):
    v=[[sum(b[x]*p[w] for x,p in enumerate(P) if x%Q==a) for w in range(len(words))] for a in range(Q)]
    four=[sum(sum((-1)**((j&a).bit_count())*v[a][w] for a in range(Q))**2 for w in range(len(words))) for j in range(Q)]
    row=sum(t*t for vs in v for t in vs)
    ck(row==F(sum(four),Q) and row<=max(four),"normalized all-character charge and word Parseval")
    if n==Q:ck(row==sum(b[x]**2*sum(u*u for u in P[x]) for x in range(n)),"whole root law includes word collision")
    cc+=len(words)*Q
 return cc
def forest():
 n=4;z=4;k=3
 b=[[F((x+1)*(1-2*((i+x)%2)),8) for x in range(n)] for i in range(k)]
 p=[[[F(((x+2*i)%5)+1,7),1-F(((x+2*i)%5)+1,7)] for x in range(n)] for i in range(k)]
 u2=[sum(v*v*sum(q*q for q in p[i][x]) for x,v in enumerate(b[i])) for i in range(k)]
 count=0
 for K in (1,2):
  for L in (1,2):
   for t in range(6):
    # First two true roots may be read individually, third root hidden in parity charge.
    B=[[sum(b[2][x]*p[2][x][w] for x in range(n) if x%2==a) for w in range(2)] for a in range(2)]
    ans=F(0)
    for x,y in product(range(n),repeat=2):
     if (y-x-t)%n>=L:continue
     subtotal=F(0)
     for a,w1,w2,w3 in product(range(2),repeat=4):
      d0=(x%2)*2+w1;d1=(y%2)*2+w2;d2=2*a+w3
      if (d1-d0-t-x)%4>=K or (d2-d1+x+y)%4>=K:continue
      sign=1-2*((x+2*y+d2)%2)
      subtotal+=p[0][x][w1]*p[1][y][w2]*B[a][w3]*sign
     ans+=abs(b[0][x]*b[1][y])*abs(subtotal)
    normB=sum(v*v for r in B for v in r)
    ck(ans**2<=K**k * L**2 *u2[0]*u2[1]*normB,"two independent forests, hidden-root signs retained until aggregation")
    count+=1
 return count
def inversion():
 ct=0
 for k in range(1,5):
  ps=allparts(k);e=defaultdict(int)
  for xs in product(range(4),repeat=k):
   g=part(tuple(x//2 for x in xs));r=part(tuple((x+1)%3 for x in xs))
   e[g,r]+=(-1)**(sum(xs)+k)*(1+prod(x+1 for x in xs))
  eq={(P,Q):sum(v for (p,q),v in e.items() if coarsens(p,P) and coarsens(q,Q)) for P in ps for Q in ps}
  for P,Q in product(ps,repeat=2):
   val=sum(mob(P,p)*mob(Q,q)*v for (p,q),v in eq.items())
   ck(val==e[P,Q],"two simultaneous equality posets, no statistical independence");ct+=1
 return ct
def duration():
 v=F(1,6);ck((F(1,3)-v)/(1-v)==F(1,5),"duration threshold")
 # To approach extremality put nonselected mass infinitesimally below v.
 for j in range(2,20):
  low=v-F(1,3*j);w=(F(1,3)-low)/(1-low)
  ck(w*1+(1-w)*low==F(1,3) and w>F(1,5),"sharp Bernoulli extremizer approaching threshold")
 return 19
print(json.dumps({"proof_sha256":"de5fcb93c27ff6f22f57ea1e190f99a4f3c7feb0c6aab968c75d1d5ab2a64d91","walsh_cells":parseval(),"root_dependent_conditional_forests":forest(),"two_poset_inversions":inversion(),"clock_load":duration(),"status":"PASS"},sort_keys=True))
