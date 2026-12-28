from fractions import Fraction as F
from itertools import product
from math import gcd
def need(c,m):
    if not c: raise RuntimeError(m)
# Integer torus map L=B^-T.
counts=[0]*4
for n in range(1,7):
 m=2**n
 for a,b in product(range(m),repeat=2):
  c,d=(3*a-4*b)%m,(-2*a+3*b)%m
  need(((3*c+4*d)%m, (2*c+3*d)%m)==(a,b),'inverse torus map')
  need(((7*a)%m==0 and b==0)==(a==b==0),'primitive anchor separation')
  counts[0]+=1
# Verify scalar coset suppression and square root gain exponents; avoid gigantic powers.
for n in range(1,100):
 for s,t in product(range(n+1),repeat=2):
  u=min(n,s+t)
  need(u-max(s-t,0)<=2*t,'HS coset exponent')
  need(u-2*max(s-t,0)<=2*t,'scalar coset exponent')
  counts[1]+=1
# independent projection trace/rank arithmetic for diagonal PSD examples.
for d in range(2,80):
 for r in range(1,d+1):
  for m in range(1,6):
   mass=[F(1,r) if i<r else F(0) for i in range(d)]
   diag=[F((i*i+3*m*i)%19,2) for i in range(d)]
   e=sum(a*b for a,b in zip(mass,diag))
   cutoff=max(1,4*e)
   good=[i for i in range(d) if diag[i]<=cutoff]
   z=sum(mass[i] for i in good)
   need(z>=F(3,4),'retained covariance')
   need(len(good)*max(mass)>=z,'dimension bound')
   counts[2]+=1
# Exact conditional capacity: if bad set of j slots, fixed good slots allow M^j names.
for M in range(2,5):
 for n in range(1,8):
  for bad in range(n+1):
   ct=sum(all(v[i]==0 for i in range(bad,n)) for v in product(range(M),repeat=n))
   need(ct==M**bad,'conditional cylinder cap')
   counts[3]+=1
print('PASS',counts)
