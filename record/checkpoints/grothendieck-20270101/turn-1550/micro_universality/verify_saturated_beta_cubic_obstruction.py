#!/usr/bin/env python3
'''Exact and finite numerical controls for saturated weight/cutoff algebra; no physical shorter-flight proof.''' 
import json, random, math
from fractions import Fraction as Q
from math import comb, prod
R=random.Random(30131); checks={}
def ck(k,p):
    if not p:raise ArithmeticError(k)
    checks[k]=checks.get(k,0)+1
# Exact physical support, monotonicity and same-p cutoff factorization including s=0.
for p in range(1,70):
 for d in [1,2,4,9,15,37,70]:
  f=[Q(1)];g=[Q(1)];h=[Q(1)]
  for k in range(1,p//d+2):
   s=p-d*k
   f.append(Q(prod(s+j for j in range(k+1)),p**(k+1)) if s>=1 else Q(0))
   g.append(Q(prod(s+j for j in range(1,k+1)),p**k) if s>=0 else Q(0))
   h.append(Q(prod(s+j for j in range(1,k)),p**(k-1)) if s>=0 else Q(0))
   if s>=0:
    ck('exact_cutoff_ratio_including_saturation',Q(comb(s+k-1,k),comb(s+k,k))==Q(s,s+k))
    ck('exact_h_g_ratio',g[-1]/(s+k)==h[-1]/p)
    T=Q(R.randrange(11,14),10);Y=T*T;y=Q(R.randrange(0,11),10);V=1+(Y-1)*y
    cd=(T**d-1)**2;c1=Y*(T**(d-1)-1)**2/V;c0=cd-c1
    ck('positive_combined_cutoff',c0>0 and c1>=0)
    ck('cutoff_exact_common_weight',g[-1]*(cd-c1*Q(s,s+k))==c0*g[-1]+c1*k*h[-1]/p)
  for seq in [f,g,h]:
   ck('positive_decreasing_saturated_weights',all(a>=b>=0 for a,b in zip(seq,seq[1:])))
# Rational monotone weights including abrupt odd terminal cut, shifted derivative comparisons.
for _ in range(1200):
    n=R.randrange(1,30);w=[Q(1)]
    for i in range(n):w.append(w[-1]*Q(R.randrange(0,11),10))
    w += [Q(0)]*64;x=Q(R.randrange(0,120),5)
    for r in [0,1,2]:
        E=sum((2*j)**r*w[2*j]*x**j/math.factorial(j) for j in range(0,n//2+2,2))
        Ed=sum((2*(j+1))**r*w[2*j+2]*x**j/math.factorial(j) for j in range(1,n//2+2,2))
        odd=sum((2*j)**r*w[2*j]*x**j/math.factorial(j) for j in range(1,n//2+2,2))
        ck('weighted_even_derivative_cap',Ed<=32*(1+E))
        ck('weighted_unshifted_odd_cap',odd<=8*x*(1+E))
        # random perturbation degree l>=2, exact absolute error coefficient bound
        l=R.randrange(2,12)
        shifted=sum((2*j+l)**r*w[2*j+l]*x**j/math.factorial(j) for j in range(n//2+2))
        ck('weighted_shifted_degree_cap',shifted<=256*(1+l**r)*(1+E))
# Strong adverse warning: shifted odd cap NEEDS degree>=2 when weights cut at odd leading count.
for x in [Q(100),Q(1000),Q(10000)]:
    # w0,w1,w2,w3=1, w4+=0; r=0, l=1 => shifted j=1 term x.
    ck('linear_perturbation_adverse',1+x>32*(1+Q(1)))
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite exact saturated weight and cut algebra, no native physical source shortening'},sort_keys=True))
