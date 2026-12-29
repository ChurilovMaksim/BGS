"""Exact independent finite algebra/negative guards only, no native or Haar limit claim."""
from itertools import product
from fractions import Fraction as F
from math import factorial,prod
n=0
def ck(x):
 global n
 if not x:raise RuntimeError('guard')
 n+=1
# Normalized analytic triangular bump coefficient cap, Parseval weights and clock indexing.
for m in range(2,130):
 d=2*(m-1);coeff=[0]*(d+1)
 for a,b in product(range(m),repeat=2):coeff[a+b]+=F(1,m*m)
 ck(sum(coeff)==1 and max(coeff)==F(1,m))
 ck(all(x*x<=F(1,m*m) for x in coeff))
 ck(all(-d<=t-s<=d and -d+1<=t+1-s<=d+1 for t,s in product(range(d+1),repeat=2)))
# Fourth central beta moment identity, exact rational for all q in moderate dimensions.
for N in range(3,100):
 for q in range(1,N):
  ms=[F(N**k)*prod(F(q+i,N+i) for i in range(k)) for k in range(5)]
  v=ms[4]-4*q*ms[3]+6*q*q*ms[2]-4*q**3*ms[1]+q**4
  rhs=F(3*q*(N-q)*(2*(N-2*q)**2+q*(N-q)*(N+2)),(N+1)*(N+2)*(N+3))
  ck(v==rhs and v>=0)
  ck(v<=9*q*q)
# Complex realification exact projector identity, also fourth phase operations.
for a,b,s,t in product(range(-4,5),repeat=4):
 v=a*s+b*t;w=b*s-a*t
 ck(v*v+w*w==(a*a+b*b)*(s*s+t*t))
 # auxiliary phase i: rotate, preserving combined quadratic form
 vv=-b*s+a*t;ww=a*s+b*t
 ck(vv*vv+ww*ww==v*v+w*w)
# Disk weight monomial normalization from direct beta polynomial integral, area pi factored.
from math import comb
for d in range(1,11):
 for j in range(0,100):
  val=sum(F((-1)**k*comb(d-1,k),j+k+1) for k in range(d))
  ck(val==F(factorial(j)*factorial(d-1),factorial(j+d)))
# Rank1 characteristic identity from exact 2x2 and 3x3 rational orthogonal rotations.
# p=z^2 - (a+d)z+det; q=z-d, q*=1-dz.
for a,b in [(F(1),F(0)),(F(-1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(12,13))]:
 for sign in (-1,1):
  d=sign*a;det=sign
  for z in [F(j,13) for j in range(-12,13)]:
   p=z*z-(a+d)*z+det;q=z-d;qs=1-d*z
   ck(p==z*q+det*qs and p-z*q==det*qs)
   if p and qs:
    G=det*qs/p
    ck(1-1/G==-z*q/(det*qs))
# Boundary modulus identity for rational points on circle including dark factor and zero factor.
angles=[(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(0),F(-1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
for a,b in product([F(j,10) for j in range(-9,10)],repeat=2):
 if a*a+b*b>1:continue
 for x,y in angles:
  diff=(x-a)**2+(y-b)**2
  denom=(1-a*x-b*y)**2+(b*x-a*y)**2
  ck(diff==denom)
  if denom:
   p=(1-a*a-b*b)/denom
   ck(p>=0)
# A finite circle-rotation action counterexample to relying on base ergodicity alone:
# trivial cocycle base cycle transitive, every fixed phase gives invariant lift.
for m in range(2,20):
 for b in range(m):
  ck({((a+1)%m,b) for a in range(m)}=={(a,b) for a in range(m)})
# Finite order cocycle with product lift ergodicity: base cycle m, lift modulus k coprime m.
from math import gcd
for m,k in product(range(2,20),repeat=2):
 if gcd(m,k)!=1:continue
 states={(t%m,t%k) for t in range(m*k)}
 ck(len(states)==m*k)
print(f'PASS {n} independent exact guards: Krylov block/bump, beta fourth moment, realification, disk beta normalization, cofactor and phase-lift negatives')
