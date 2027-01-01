#!/usr/bin/env python3
'''Exact rational finite checks: total-degree Beta duration rows; not physical geometry.''' 
import json
from fractions import Fraction as Q
from math import comb, factorial, prod
from random import Random
import sys
rng=Random(170101)
checks={}
def ck(label, x, y):
    if x!=y: raise ArithmeticError(f'{label}: {x!r} != {y!r}')
    checks[label]=checks.get(label,0)+1

def betaint(n,r,s,Y):
    return sum(Q(comb(s,x)*factorial(n+s-x)*factorial(r+x),factorial(n+r+s+1))*Y**x for x in range(s+1))
def direct(p,d,n,r,offset,Y):
    # offset=1: principal degree k=n+r. offset=d: cutoff degree k=n+r+1.
    s=p-d*(n+r)-offset
    if s<0: return Q(0)
    return sum(comb(s-x+n,n)*comb(x+r,r)*Y**(d*r+x) for x in range(s+1))
def beta(p,d,n,r,offset,Y):
    s=p-d*(n+r)-offset
    if s<0:return Q(0)
    k=n+r
    return Y**(d*r)*comb(s+k+1,k+1)*Q(factorial(k+1),factorial(n)*factorial(r))*betaint(n,r,s,Y)
for d in [1,2,3,7,13]:
  for n in range(6):
   for r in range(6):
    for offset in (1,d):
     for s in (-2,-1,0,1,3,8):
      p=d*(n+r)+offset+s
      Y=rng.choice([Q(0),Q(1),Q(2,3),Q(7,5),Q(-2,3)])
      ck('beta_binomial_exact_including_support',direct(p,d,n,r,offset,Y),beta(p,d,n,r,offset,Y))
for k in range(8):
 for d in [1,2,4,11]:
  for s in (-2,-1,0,1,3,7):
   p=k*d+s
   if p<1:continue
   N=47; Y=Q(5,4)
   principal=sum(Q(factorial(n)*factorial(k-n),N**k)*direct(p,d,n,k-n,1,Y) for n in range(k+1))
   expected=Q(0) if s<1 else Q(factorial(k+1)*comb(p-k*d+k,k+1),N**k)*sum(Y**(d*(k-n))*betaint(n,k-n,s-1,Y) for n in range(k+1))
   ck('principal_full_homogeneous_row',principal,expected)
   fk=Q(0) if s<1 else Q(prod(p-k*d+h for h in range(k+1)),p**(k+1))
   ck('principal_gamma_prefactor',expected, Q(0) if s<1 else p*Q(p,N)**k*fk*sum(Y**(d*(k-n))*betaint(n,k-n,s-1,Y) for n in range(k+1)))
   if k==0:continue
   cutoff=sum(Q(factorial(n)*factorial(k-1-n),N**k)*direct(p,d,n,k-1-n,d,Y) for n in range(k))
   expected=Q(0) if s<0 else Q(factorial(k)*comb(p-k*d+k,k),N**k)*sum(Y**(d*(k-1-n))*betaint(n,k-1-n,s,Y) for n in range(k))
   ck('cutoff_full_homogeneous_row',cutoff,expected)
   gk=Q(0) if s<0 else Q(prod(p-k*d+h for h in range(1,k+1)),p**k)
   ck('cutoff_gamma_prefactor',expected,Q(0) if s<0 else Q(p,N)**k*gk*sum(Y**(d*(k-1-n))*betaint(n,k-1-n,s,Y) for n in range(k)))
# Direct and reflected clock bound, exact constant comparison and R coefficient.
for p in range(1,36):
 for Y in [Q(-1,2),Q(0),Q(1),Q(7,4)]:
  ck('constant_template_exact',-p*betaint(0,0,p-1,Y),-sum(Y**j for j in range(p)))
for N in range(3,19):
 for p in range(N):
  for a in range(p+1):
   for b in range(p+1):
    if a+b>=N:continue
    ck('no_reflection_below_half',2*(p+N-a-b)>N,True)
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'exact finite rational duration transform and clock algebra only'},sort_keys=True))
