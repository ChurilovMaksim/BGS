from itertools import product,combinations
from fractions import Fraction as F
import random,sys,math
rng=random.Random(19531954);count=0
def ck(p):
 global count
 if not p:raise ArithmeticError(f'check {count} failed')
 count+=1
# Finite fourth-root phase distribution of rank-one projectors.
# E(P_ij P_kl), complex phases average exactly via exponent mod 4.
for n in range(2,7):
 for i,j,k,l in product(range(n),repeat=4):
  ex=[0]*n
  for a,b in [(i,1),(j,-1),(k,1),(l,-1)]:ex[a]+=b
  flat=F(1,n*n) if all(a%4==0 for a in ex) else F(0)
  coord=F(1,n) if i==j==k==l else F(0)
  val=F(1,n+1)*coord+F(n,n+1)*flat
  ck(val==F(int(i==j and k==l)+int(i==l and j==k),n*(n+1)))
  # channel with independent +/-1 phase: T(X)=X-(PX+XP)+2PXP
  coeff=F(int(i==k and j==l))*(1-F(2,n))+2*F(int(i==j and k==l)+int(i==k and j==l),n*(n+1))
  a=F(n-1,n+1)
  expect=a*int(i==k and j==l)+(1-a)*F(int(i==j and k==l),n)
  ck(coeff==expect)
for n in range(2,12):
 for r in range(n+1):
  subsets=list(combinations(range(n),r))
  for i,j in combinations(range(n),2):
   exactly=sum((i in a)!=(j in a) for a in subsets)
   ck(F(exactly,len(subsets))==F(2*r*(n-r),n*(n-1)))
  for mu in [F(-1),F(0),F(1,2),F(1)]:
   b=1-F(r,n)*(1-mu)
   a=1-F(2*r*(n-r),n*n-1)*(1-mu)
   # ζ∈{±1} with mean mu, exact trace and channel determinant scalar
   mean=F(1+mu,2)*n+F(1-mu,2)*(n-2*r)
   square=F(1+mu,2)*n*n+F(1-mu,2)*(n-2*r)**2
   ck(mean==n*b);ck(square==1+(n*n-1)*a)
# Exceptional projection random independent centered diagonal coordinates, exact.
for n in range(2,9):
 for _ in range(10):
  # projection onto span of a subset of pair differences, mutually disjoint
  r=rng.randrange(n//2+1)
  vs=[F(rng.randrange(1,5),10) for i in range(n)]
  total=F(0)
  for signs in product((-1,1),repeat=n):
   d=[a*b for a,b in zip(vs,signs)]
   total+=sum((d[2*j]-d[2*j+1])**2/2 for j in range(r))/n
  exp=sum(v**2 for v in vs[:2*r])/(2*n)
  ck(total/2**n==exp)
  ck(exp<=max(vs)**2*F(r,n))
# Spectral near/far projection elementary residual inequality for diagonal Q
for _ in range(400):
 n=6;xs=[F(rng.randrange(-4,5),7) for _ in range(n)]
 lamb=[F(rng.randrange(-10,11),7) for _ in range(n)]
 R=F(rng.randrange(1,5),7)
 far=sum(x*x for x,l in zip(xs,lamb) if abs(l)>R)
 res=sum(x*x*l*l for x,l in zip(xs,lamb))
 ck(far*R*R<=res)
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} finite exact rank-port moments, subset channels, covariance, spectral-residual algebra; no full rigidity or native statistical proof.')
