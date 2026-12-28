#!/usr/bin/env python3
"""Finite signed echo orientation and actual coarse-center combinatorics; not native analytic gap proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import random

# Signed finite-difference direction j times, followed by oriented integration.
orient=0
for j in range(1,18):
 for eps in [-1,1]:
  for K in [9,25,41,81,125]:
   eta=F(1,K); d=eps*eta
   diff=sum((-1)**(j-l)*comb(j,l)*(d*l)**j for l in range(j+1))
   assert diff==factorial(j)*d**j
   assert diff*d==factorial(j)*eps**(j+1)*eta**(j+1)
   orient+=1

# Exact finite cosine filter: reversing translations interchanges the two
# additive residue indicators. Physical outgoing/incoming signs are not
# folded into this mark sign; balance remains per sign class.
filters=0
for K in [9,25,41,81,125]:
 for q in range(1,min(9,(K+1)//2)):
  assert 0<2*q<K
  for k in range(-2*K,2*K+1):
   target=F(int((k+q)%K==0)+int((k-q)%K==0),2)
   for eps in [-1,1]:
    actual=F(int((eps*k+q)%K==0)+int((eps*k-q)%K==0),2)
    assert actual==target; filters+=1

# Actual within-sign equality-class Haar variance elementary model: each
# distinct class representative independent uniform two-point test has zero
# cross-covariance, including the opposite sign function. Enumerate cases
# where total signed charge cancels but distinct sign classes do not.
variance=0; mixed_bad=0
for c in range(1,5):
 for charges in product(range(-2,3),repeat=c):
  for signs in product([-1,1],repeat=c):
   vals=[sum(b*e*z for b,e,z in zip(charges,signs,point)) for point in product([-1,1],repeat=c)]
   assert F(sum(vals),len(vals))==0
   v=F(sum(x*x for x in vals),len(vals))
   assert v==sum(b*b for b in charges)
   assert (v==0)==all(b==0 for b in charges)
   if sum(charges)==0 and any(charges):
    assert v>0; mixed_bad+=1
   variance+=1

# Two loss estimates at a witness and a direct exact SOS certificate.
loss=0
for x,y,z in product(range(13),repeat=3):
 lhs=(x+y)**2+(x+2*y+z)**2
 rhs=8*(x*x+y*y+z*z)
 assert rhs-lhs==(x-y)**2+(2*x-y)**2+(x-z)**2+(y-2*z)**2+2*z*z
 assert lhs<=rhs; loss+=1

# Count true full signed row label fibers under coarse moduli; exact
# full-residue zero-sign equality is never replaced by coarse equality.
fibers=0; labels=0; ie_distinct=0
for N in [9,15,21,25,27,41,45]:
 for K in [k for k in range(1,N+1) if N%k==0]:
  h=N//K
  for eps in [-1,1]:
   vals={a:set() for a in range(K)}
   for x,y in product(range(N),repeat=2):
    b=(x+eps*y)%N; vals[b%K].add(b)
    if b%K==0 and b%N!=0: ie_distinct+=1
   assert all(len(v)==h for v in vals.values())
   assert len(set.union(*vals.values()))==N
   assert sum(map(len,vals.values()))==N
   if N<=25:
    for d in [1,2,3]:
     row_calendars=list(product(range(N),repeat=d)); counts={}
     for w in row_calendars:
      a=tuple(z%K for z in w); counts[a]=counts.get(a,0)+1
     assert len(counts)==K**d
     assert all(x==h**d for x in counts.values())
     assert sum(counts.values())==N**d; labels+=len(row_calendars)
   fibers+=1
assert ie_distinct>0

# Disjoint exact-center sum including at most one zero; arbitrary signed
# bounded scalar weights modeled by exact rational score errors.
rng=random.Random(44); unions=0
for K in [3,5,9,25]:
 centers=list(product(range(K),repeat=2)); zero=(0,0)
 for _ in range(200):
  subset=set(rng.sample(centers,rng.randrange(len(centers)+1)))
  lam=F(rng.randrange(-100,101),17); tol=F(1,1000)
  coeff={a:F(rng.randrange(-10,11),10) for a in subset}
  err={a:tol*F(rng.randrange(-1,2),1) for a in subset}
  score=sum((coeff[a]*(lam*(a==zero)+err[a]) for a in subset),F(0))
  expected=lam*coeff.get(zero,0)
  assert abs(score-expected)<=len(subset)*tol
  unions+=1
# Log-alphabet ratio and tiny ordinary cardinal fraction are different.
scales=0
for n in [12,25,81,256,1024,4096]:
 for m in [2,3,int(n**0.75)]:
  if m>=n: continue
  for d in [1,7,23]:
   assert F((n-m)*d,n*d)==1-F(m,n)
   assert 41**((n-m)*d)*41**(m*d)==41**(n*d)
   assert F(1,41**(m*d))<1
   scales+=1
print(f'Signed orientation {orient}, even-filter exact residues {filters}, class-variance {variance} (nonzero total-zero charges {mixed_bad}).')
print(f'Witness loss SOS {loss}; exact congruence fibers {fibers}, full row calendars {labels}, coarse-not-exact examples {ie_distinct}.')
print(f'Disjoint exact-center weighted pedestal controls {unions}; log vs cardinal scales {scales}.')
print('PASS: narrow signed arithmetic and raw union constituents; no deterministic unrestricted signed sum estimate.')
