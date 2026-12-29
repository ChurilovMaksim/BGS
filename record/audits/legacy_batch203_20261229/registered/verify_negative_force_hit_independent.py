#!/usr/bin/env python3
"""Rank/no-short-return, cyclic signed Ward inclusion multiplicities, separated-triple direct tests."""
import itertools as I, math, collections, random
import numpy as np
from fractions import Fraction as F
def need(p,msg):
 if not p:raise RuntimeError(msg)
def rank(A):
 A=[list(map(F,row)) for row in A];k=0
 for j in range(len(A[0])):
  i=next((i for i in range(k,len(A)) if A[i][j]),None)
  if i is None:continue
  A[i],A[k]=A[k],A[i]
  for l in range(k+1,len(A)):
   if A[l][j]:
    a=A[l][j]/A[k][j];A[l]=[x-a*y for x,y in zip(A[l],A[k])]
  k+=1
  if k==len(A):return k
 return k
def ranktest():
 ncase=0;rng=random.Random(434)
 for m in range(5,20):
  for s in range(1,m):
   B=np.zeros((m,m),int)
   for i in range(m):
    for j,c in ((i-1,-1),(i,6),(i+1,-1)):
     B[i,(j+s)%m]+=c;B[i,j%m]-=c
   o=m//math.gcd(m,s)
   for k in range(1,min(4,o-1)+1):
    for _ in range(4):
     J=rng.sample(range(m),k);need(rank(B[J,:])==k,'overlap stencil row rank');ncase+=1
 return ncase
def poisson_fixture():
 # Uniform unitary DFT transition: each independent label is exactly uniform on any one cyclic positive word.
 tests=0
 for n,m,s in ((3,8,3),(5,6,2),(4,7,3)):
  a=np.indices((n,)*m,dtype=np.int8).reshape((m,-1))
  c=6*a-np.roll(a,1,axis=0)-np.roll(a,-1,axis=0);r=(np.roll(c,-s,axis=0)-c)%n
  for i in range(m):
   obs=np.bincount(r[i],minlength=n);need(max(obs)==min(obs),'single uniform-curvature row for flat fixture')
   for j in range(i+1,m):
    z=np.bincount(r[i]*n+r[j],minlength=n*n)
    # coefficients may lose rank modulo composite: only assert where some pair of pivot columns gives a unit minor.
    rows=np.zeros((2,m),int)
    for k,t in enumerate((i,j)):
     for a0,b in ((t-1,-1),(t,6),(t+1,-1)):rows[k,(a0+s)%m]+=b;rows[k,a0%m]-=b
    minors=[rows[0,u]*rows[1,v]-rows[1,u]*rows[0,v] for u,v in I.combinations(range(m),2)]
    if any(math.gcd(int(d),n)==1 for d in minors):need(max(z)==min(z),'wrong product for two independent difference rows')
    tests+=1
  J=collections.Counter()
  for mask in range(1<<m):
   for j in range(1<<m):
    if mask&j==mask:J[j]+=1
  need(all(v==1<<(j.bit_count()) for j,v in J.items()),'inclusion-exclusion total variation multiplier')
 return tests
if __name__=='__main__':print(f'PASS {ranktest()} exact-rational nonzero stencil ranks including periodic/overlapping near dates, {poisson_fixture()} direct flat cyclic-word color intersections with composite-minor fallback, exact global Bonferroni counting multiplicities.')
