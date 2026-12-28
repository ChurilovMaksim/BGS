# Small finite interface checks, not proofs of Vinogradov or subgroup bound.
if not __debug__: raise RuntimeError("Run without optimization; assertions required")
from fractions import Fraction
from math import gcd
from itertools import product
assert len([a for a in range(56) if gcd(a,56)==1])==24
# Residue projection via counts of primitive classes, checked without exponential float.
from sympy import Poly, symbols, cyclotomic_poly
z=symbols('z'); q=56; Phi=Poly(cyclotomic_poly(q,z),z)
for d in range(q):
 P=Poly(sum(z**((k*d)%q) for k in range(q)),z)
 assert P.rem(Phi).as_expr()==(56 if d==0 else 0)
# Cayley fiber identity and exact missing point (1,1), all nonzero t tested.
count=0
for p in (3,5,7,11,17,23,41):
 for t in range(p):
  assert ((2-t)*(-2-t)-t*t)%p==(-4)%p
  if t:
   for x in range(1,p):
    for y in range(1,p):
     f=((2-t)*x*y+t*x+t*y-2-t)%p
     if x==1 or y==1: assert (f==0)==(x==y==1)
     else:
      c=(x+1)*pow(x-1,-1,p)+(y+1)*pow(y-1,-1,p)
      assert (f==0)==(c%p==t);count+=1
# CUE normalization and exact quadratic coefficient.
for n in range(2,100):
 assert sum(m*(n-m) for m in range(1,n))==n*(n*n-1)//6
 assert sum(m*m*(n-m) for m in range(1,n))==n*n*(n*n-1)//12
print('PASS phi56, 56 exact cyclotomic projectors,',count,'finite Cayley fiber equivalences, 98 CUE coefficient pairs')
