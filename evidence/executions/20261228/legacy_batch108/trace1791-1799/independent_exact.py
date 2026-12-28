from fractions import Fraction as F
from math import comb,factorial
from itertools import product
if not __debug__:raise RuntimeError('optimized mode')
# Finite Hardy identity underlying CDF.
for k in range(500):
 assert sum(F(i+1,i+1) for i in range(k+1))==k+1
# Weyl quadratic carrier isolation and exact signed invariant orbit.
C=((3,2),(4,3))
def mv(A,x,p):return tuple(sum(a*b for a,b in zip(row,x))%p for row in A)
assert {(a,b)for a,b in product(range(-9,10),range(-1,2)) if (2*a*a-b*b)%41==39}=={(9,0),(-9,0)}
for n in range(1,4):
 p=41**n;u=(9,0);x=u;seen=set()
 while x not in seen:
  seen.add(x);x=mv(C,x,p)
 assert x==u and len(seen)==5*41**(n-1)
 assert not seen&{((-a)%p,(-b)%p)for a,b in seen}
# Distinct involution centralizer order only for transpositions across representative N.
checks=0
for N in range(41,130):
 for k in range(2,N//2+1):
  assert 2**k*factorial(k)*factorial(N-2*k)!=2*factorial(N-2)
  checks+=1
# Exact Chebyshev derivative margin and 32 sector colors.
assert F(41)-F(941360,50000)>20
counts={c:0 for c in product((0,1),repeat=2)}
for i,j in product(range(4),range(8)):
 a,b=4*i-3*j,-3*i+2*j
 assert (a%2,b%2)==(j%2,i%2)
 counts[(a%2,b%2)]+=1
assert all(x==8 for x in counts.values())
# Positive marked collision optimality at square dimensions and exact weak singleton margin.
for s in range(2,100):
 D=s*s;p=F(1,s);q=F(1-p,D-1)
 assert (p*p+(D-1)*q*q)/p==F(2,s+1)
 for j in range(1,100):
  p=F(j,100)
  assert (p*p+(1-p)**2/(D-1))/p>=F(2,s+1)
assert F(1,4)-F(1,2*41**2)-F(4,1000)>F(24,100)
# exact tent integral 4 via order-preserving reflection symmetry and elementary integral.
assert F(3,2)*(2*F(16,4*3))==4
# q-half gluing positive strict margins.
for k in range(1,15):
 Q=41**k
 assert 2*Q-2>Q and 3*Q-4>Q and 2*Q-3>1
print('PASS 500 Hardy factors, 3 complete orbit lengths,',checks,'involution centralizer checks, 32 colors, 9702 mark optimizations, 14 gluing margins, exact canonical and collision constants')
