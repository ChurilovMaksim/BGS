#!/usr/bin/env python3
'''Finite toy exact Green packet locality, product-gate expansion, corrupted-row schedule bounds. No physical W6 certification.'''
import json, random
from fractions import Fraction as Q
from math import comb, factorial
R=random.Random(31011);checks={}
def ck(k,p):
 if not p:raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
# Exact linear stable cyclic Green recurrence and local cutoff extension.
for _ in range(120):
 k=R.randrange(2,12);d=R.randrange(5,12);m=k*d;r=Q(1,5)
 seam=[R.randrange(-2,3) for j in range(k)]
 e=[Q(seam[t//d]) if t%d==0 else Q(0) for t in range(m)]
 v=[sum(r**j*e[(t-1-j)%m] for j in range(m))/(1-r**m) for t in range(m)]
 for t in range(m):ck('cyclic_green_exact_recurrence',v[(t+1)%m]==r*v[t]+e[t])
 # finite periodic vs infinite terminal true extension (forcing zero outside window), same local segment
 for n in range(1,4):
  # selected packet around seam index0, t∈[-d//2,d//2], include n full neighbor blocks
  trunc=lambda t:sum(r**j*e[(t-1-j)%m] for j in range(max(0,t+n*d)) )
  for t in range(-d//2,d//2+1):
   L=t+n*d
   bound=Q(2)*r**max(0,L)/(1-r)
   ck('green_local_tail_sup',abs(v[t%m]-trunc(t))<=bound)
# Product pulse telescopes exactly and defect expansion support cardinalities.
def C(x):return Q(1) if x<=1 else Q(0) if x>=2 else 2-x
for _ in range(500):
 q=R.randrange(2,15);U=[Q(R.randrange(0,100),10**5) for i in range(q)];total=Q(0)
 import math
 while max(U)<3:
  lam=Q(R.randrange(500,601),100);A=math.prod(C(x) for x in U);U=[lam*x for x in U];B=math.prod(C(x) for x in U)
  total+=A-B;ck('product_pulse_positive',A>=B>=0)
 ck('product_pulse_telescope',total==1)
 a=[Q(R.randrange(1,10),10) for j in range(q)];e=[Q(R.randrange(-3,4),10000) for j in range(q)]
 # algebraic product local increments through iterated single-factor identity
 base=math.prod(a);new=math.prod(a[j]+e[j] for j in range(q))
 delta=sum(e[j]*math.prod(a[i]+e[i] for i in range(j))*math.prod(a[i] for i in range(j+1,q)) for j in range(q))
 ck('factor_telescope_exact',new-base==delta)
# Exact schedule count bound, no k! unpaid.
for p in range(2,80):
 for k in range(2,p+1):
  for d in [1,2,5]:
   if k*d>p:continue
   exact=factorial(k)*comb(p-k*d+k-1,k-1)
   ck('duration_permutation_majorant',exact<=k*p**(k-1))
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite linear Green locality proxy and exact algebra only'},sort_keys=True))
