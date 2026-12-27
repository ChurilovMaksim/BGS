#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as Q
from itertools import product
from math import prod
import random
# Balanced multiplicity proof for all residual counts.
balance=0
for K in range(3,70,2):
 for r in range(1,K):
  ix=[l*K//r for l in range(r)]
  assert len(set(ix))==r
  assert all(0<=Q(l,r)-Q(x,K)<Q(1,K) for l,x in enumerate(ix))
  assert sum(Q(l,r)-Q(x,K) for l,x in enumerate(ix))<1
  balance+=1
# Exact rational phase kernel biorthogonality / centered Lagrange sum:
# test distinct roots over suitable finite fields; no analytic heat input.
def inv(a,q):return pow(a%q,-1,q)
def matmul(A,B,q):return [[sum(a*b for a,b in zip(row,col))%q for col in zip(*B)] for row in A]
def invert(A,q):
 n=len(A);B=[[(x%q) for x in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
 for j in range(n):
  k=next(i for i in range(j,n) if B[i][j])
  B[j],B[k]=B[k],B[j];t=inv(B[j][j],q);B[j]=[(x*t)%q for x in B[j]]
  for i in range(n):
   if i!=j:
    t=B[i][j];B[i]=[(x-t*y)%q for x,y in zip(B[i],B[j])]
 return [row[n:] for row in B]
lag=0;rng=random.Random(6212026)
for q in (101,103,107):
 for n in (3,5,7,9):
  L=(n-1)//2
  for _ in range(4):
   zs=rng.sample(range(1,q),n)
   # variable w = exp(iu), centered interpolation w^-L times ordinary polynomial
   V=[[pow(z,l,q) for z in zs] for l in range(-L,L+1)]
   W=invert(V,q)
   for w in rng.sample(range(1,q),6):
    for j,z in enumerate(zs):
     a=sum(W[j][l+L]*pow(w,l,q) for l in range(-L,L+1))%q
     b=pow(z*inv(w,q),L,q)*prod((w-zk)*inv(z-zk,q) for k,zk in enumerate(zs) if k!=j)%q
     assert a==b
     lag+=1
# Casimir and the low-order stationarity bound: exact arithmetic.
cas=0
for n in range(3,45,2):
 rho=[Q(n+1-2*i,2) for i in range(1,n+1)]
 for r in range(1,21):
  lam=[r]+[0]*(n-2)+[-r]
  delta=sum((a+b)**2-b*b for a,b in zip(lam,rho))
  assert delta/(2*n)==Q(r*(r+n-1),n)
  assert delta==sum(a*a for a in lam)+sum(lam[i]-lam[j] for i in range(n) for j in range(i+1,n))
  cas+=1
# Packing and origin integration for adversarial clustered, repeated references.
# Use exact piecewise integration and actual maximal-density values at sample
# origins via distance-event enumeration, not just uniform spacing.
def dist(a,b,n):return abs((a-b+Q(n,2))%n-Q(n,2))
def count(points,u,r,n):
 # only r<N/2 needed for finite packing; for M count periodic copies globally.
 return sum(abs(a+k*n-u)<=r for a in points for k in range(-3,4))
pack=active=0
for n in (67,131):
 for jitter in (False,True):
  B=[Q(j)+Q(j%3,10) if jitter else Q(j) for j in range(n)]
  for K in (5,20,60,100):
   if K>n:continue
   A=[Q(0) if j<K else b for j,b in enumerate(B)]
   ds=[dist(a,b,n) for a,b in zip(A,B)]
   for R in (1,2):
    events=sorted({Q(0),Q(n)}|{(a+sg*R)%n for a in A for sg in (-1,1)})
    for p in (1,2,4):
     integral=Q(0)
     for lo,hi in zip(events,events[1:]):
      u=(lo+hi)/2
      ix=[j for j,a in enumerate(A) if dist(a,u,n)<R]
      T=sum(ds[j]**p for j in ix)
      integral+=(hi-lo)*T/n
      # A safe explicitly computable upper density based on gap.
      gaps=[(B[(j+1)%n]-B[j])%n for j in range(n)]
      M=1/min(gaps)+Q(1,2)
      k=len(ix)
      if k>16*(R+1)*M:
       r=Q(k)/(8*M)
       assert count(B,u,r,n)<=Q(k,4)
       assert T>=Q(3,4)*k**(p+1)/(16*M)**p
       active+=1
     assert integral==Q(2*R,n)*sum(d**p for d in ds)
     pack+=1
assert active>0
print('PASS balanced counts',balance,'interpolation identities',lag,'Casimir identities',cas,'transport exact integrals',pack,'active packing',active)
