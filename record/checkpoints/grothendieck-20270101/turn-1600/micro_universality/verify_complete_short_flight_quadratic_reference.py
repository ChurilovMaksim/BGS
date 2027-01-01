#!/usr/bin/env python3
'''Finite rational reference monotonicity (not physical source or asymptotic threshold proof).'''
import json, random
from fractions import Fraction as Q
from math import prod, factorial
R=random.Random(31011);checks={}
def ck(k,p):
 if not p:raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
# Exact products weighted by powers of p for monotonic complete leading reference.
for _ in range(220):
 N=R.randrange(10,100);d=R.randrange(1,11);Z=Q(R.randrange(0,100),7);y=Q(R.randrange(0,21),20);b=Q(1,16384);c0=b*d;c1=b*d*d
 prev=Q(0)
 for p in range(1,60):
  t=Q(p,N);x=abs(Z)*t*t*abs(1-2*y)/2
  E=b*p
  for j in range(2,p//(2*d)+1,2):
   k=2*j;s=p-d*k
   f=Q(prod(s+h for h in range(k+1)),p**(k+1)) if s>=1 else Q(0)
   g=Q(prod(s+h for h in range(1,k+1)),p**k)
   h=Q(prod(s+j for j in range(1,k)),p**(k-1))
   ck('principal_monotone_degree_product',p*f*t**k==Q(prod(s+h for h in range(k+1)),N**k))
   ck('cutoff_monotone_degree_product',g*t**k==Q(prod(s+h for h in range(1,k+1)),N**k))
   ck('shift_cutoff_monotone_degree_product',h*t**k/p==Q(prod(s+h for h in range(1,k)),N**k))
   E+=(b*p*f+c0*k*g+c1*k*k*h/p)*x**j/factorial(j)
  ck('full_reference_monotone',E>=prev>=0)
  ck('reference_dominates_constant',E>=b*p)
  prev=E
# Finite coefficient exact perturbation of symmetric quadratic polynomial, sample with severe source cutoff.
for _ in range(1000):
 n=R.randrange(2,40);x=Q(R.randrange(0,100),3);w=[Q(1)]
 for i in range(n):w.append(w[-1]*Q(R.randrange(1,11),10))
 w+= [Q(0)]*50
 A=[sum((2*j)**r*w[2*j]*x**j/factorial(j) for j in range(0,n//2+2,2)) for r in range(3)]
 # finite small-degree coefficient perturbation, not an actual H law
 l=R.randrange(2,12);e=Q(R.randrange(-100,101),10**5)
 for r in range(3):
  delta=e*sum((2*j+l)**r*w[2*j+l]*(-x)**j/factorial(j) for j in range(n//2+2))
  ck('perturbation_relative_saturated_reference',abs(delta)<=256*abs(e)*(1+l**r)*(1+A[r]))
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite exact monotone reference and shifted-degree algebra only'},sort_keys=True))
