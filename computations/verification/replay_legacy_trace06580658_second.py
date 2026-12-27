if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import factorial
from itertools import product
n=0
def ck(v):
 global n
 assert v
 n+=1
# Independent exact enumeration of allowed excess budgets and suppression.
for B in range(2,160):
 for c in range(1,B//2+1):
  for u in range(2):
   if c==1 and u==0: continue
   for j in range(min(3,B-2*c)+1):
    a=F(B-3*j,2); b=1-u-F(B-j,2)
    if B<3*j:
     ck(a<=-F(1,2) and b<=-1)
    else:
     ck(a/3+b+F(6,100)*B<=-F(B,50))
for B in range(4,160):
 for j in range(min(3,B-2)+1):
  a=F(B-3*j,2);b=1-F(B-j,2)
  if B<3*j:ck(a<=-F(1,2) and b<=0)
  else:ck(a/3+b<=-F(B,12))
# terminalization: slide each cut by <J cannot turn a >=101J gap below 100J
for J in range(1,50):
 for old,new in product(range(J),repeat=2):
  ck(101*J+new-old>=100*J)
# finite profile parity and partition coefficients (2p+3q modulo 4)
for p,q in product(range(0,80,2),range(80)):
 k=2*p+3*q
 ck((-k)%4==q%4)
 ck(k-2*(p+q)==q)
# Beta-binomial identity for ideal dimer normalization p+1 Poisson odd.
for p in range(0,100,2):
 ck(F(1,factorial(p)*(p+1))==F(1,factorial(p+1)))
print("exact guards:",n)
