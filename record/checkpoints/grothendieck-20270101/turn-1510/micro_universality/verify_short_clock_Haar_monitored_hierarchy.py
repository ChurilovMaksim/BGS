#!/usr/bin/env python3
"""Exact Gaussian/Weyl-cycle budget controls without assert disabling."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product, combinations
from math import factorial, prod
import json
from collections import defaultdict

counts=defaultdict(int)
def req(t,x):
 if not x: raise RuntimeError(t)
 counts[t]+=1

@lru_cache(None)
def partitions(n,lo=1):
 if n==0: return ((),)
 return tuple((j,)+tail for j in range(lo,n+1) for tail in partitions(n-j,j))
@lru_cache(None)
def Bpoly(m,sgn):
 D=defaultdict(int)
 for p in partitions(m):
  den=prod(factorial(p.count(q)) for q in set(p))
  D[tuple(sorted(sgn*j for j in p))] += (-1)**(len(p)-1)*factorial(len(p))//den
 return dict(D)
def polyprod(A,B):
 D=defaultdict(int)
 for a,v in A.items():
  for b,w in B.items(): D[tuple(sorted(a+b))]+=v*w
 return {a:v for a,v in D.items() if v}

def moment_calc(N,q):
 @lru_cache(None)
 def S(clocks):
  if not clocks: return 1
  a,rest=clocks[0],clocks[1:]; n=len(rest)
  total=0
  for k in range(n+1):
   for inds in combinations(range(n),k):
    inds=frozenset(inds)
    j=a+sum(rest[l] for l in inds)
    if j%q==0:
     total+=factorial(k)*N*S(tuple(rest[l] for l in range(n) if l not in inds))
  return total
 def mom(clocks): return F(S(tuple(sorted(clocks))),prod(range(N,N+len(clocks))))
 return mom

# Compare exact permutation cycle Wick with recurrence for small signed rows.
for N,q in [(6,3),(8,4),(12,6)]:
 calc=moment_calc(N,q)
 for clocks in [(-2,1,1),(3,-1,2,-4),(0,1,-1),(2,2,-2,-2),(0,0,0),(1,2,3)]:
  s=0; k=len(clocks)
  for pi in permutations(range(k)):
   seen=set(); cs=[]
   for a in range(k):
    if a in seen: continue
    x=a; v=0
    while x not in seen: seen.add(x);v+=clocks[x];x=pi[x]
    cs.append(v)
   s+=N**len(cs) if all(v%q==0 for v in cs) else 0
  req('cycle_recursion_vs_independent_permutation',calc(clocks)==F(s,prod(range(N,N+k))))

# Clock arrays q and 2q, same N, same determinant 1 with even multiplicities,
# identical p_j=0 for 1<=j<q. Full two-shore polynomial budget matched exactly.
# q=3,4,5 checks all partitions up to q-1; q=6 uses representative lists.
for q in [3,4,5,6]:
 N=4*q; J=q-1; P=moment_calc(N,q); Q=moment_calc(N,2*q)
 L=[p for j in range(J+1) for p in partitions(j)]
 if q==6: L=[p for p in L if len(p)<=3 or all(x==1 for x in p)]
 for A,B in product(L,repeat=2):
  pol={():1}
  for m in A: pol=polyprod(pol,Bpoly(m,-1))
  for n in B: pol=polyprod(pol,Bpoly(n,1))
  expected1=sum(v*P(a) for a,v in pol.items()); expected2=sum(v*Q(a) for a,v in pol.items())
  req('full_two_shore_exact_budget',expected1==expected2)
  req('weighted_clock_support',all(-sum(x for x in a if x<0)==sum(A) and sum(x for x in a if x>0)==sum(B) for a in pol))
 # Tight first unmatched clock test: both shores q>J, moments no longer equal.
 pol=polyprod(Bpoly(q,-1),Bpoly(q,1))
 y1=sum(v*P(a) for a,v in pol.items()); y2=sum(v*Q(a) for a,v in pol.items())
 req('outside_budget_actual_difference',y1!=y2)
print(json.dumps({'status':'PASS','checks':dict(counts),'total':sum(counts.values())},sort_keys=True,indent=2))
