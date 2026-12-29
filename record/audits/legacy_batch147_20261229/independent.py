from fractions import Fraction as F
from itertools import product,permutations
import random,sys
rng=random.Random(19631964);count=0
def ck(x):
 global count
 if not x:raise ArithmeticError(f'check {count} failed')
 count+=1
# exact Gaussian rational inverse and derivative-cotangent pair antisymmetry.
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def con(a):return a[0],-a[1]
def inv(a):
 q=a[0]**2+a[1]**2;return a[0]/q,-a[1]/q
I=(F(0),F(1))
def point(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
for a,b in product([F(i,7) for i in range(-9,10)],repeat=2):
 if a==b:continue
 za,zb=point(a),point(b)
 pa=mul(mul(I,za),inv(add(za,neg(zb))))
 pb=mul(mul(I,zb),inv(add(zb,neg(za))))
 ck(pb==neg(con(pa)))
 # cot((theta_a-theta_b)/2) = imaginary product ratio
 ratio=mul(za,con(zb));cot=ratio[1]/(1-ratio[0])
 ck(2*pa[0]==cot)
# actual Gram of rational doubly stochastic mixtures: symmetry, centering.
for n in range(2,8):
 for _ in range(40):
  P=[[F(0) for j in range(n)] for i in range(n)]
  for w in (1,2,3):
   p=rng.sample(range(n),n)
   for i,j in enumerate(p):P[i][j]+=F(w,6)
  C=[[sum(P[i][a]*P[i][b] for i in range(n)) for b in range(n)] for a in range(n)]
  for a in range(n):
   ck(sum(C[a])==1)
   for b in range(n):ck(C[a][b]==C[b][a])
  v=[F(rng.randrange(-3,4),5) for _ in range(n)]
  qa=sum(v[a]*(C[a][b]-F(1,n))*v[b] for a,b in product(range(n),repeat=2))
  v0=[i-sum(v)/n for i in v]
  qb=sum(sum(P[i][a]*v0[a] for a in range(n))**2 for i in range(n))
  ck(qa==qb and qa>=0)
# exact independent equality-classes and mixed sign squared charges.
for r in range(1,7):
 for signs in product((-1,1),repeat=r):
  plus=sum(s==1 for s in signs);minus=r-plus
  match=[p for p in permutations(range(r)) if all(signs[a]==signs[p[a]] for a in range(r))]
  import math
  ck(len(match)==math.factorial(plus)*math.factorial(minus))
  dr=lambda k:sum(all(i!=p[i] for i in range(k)) for p in permutations(range(k)))
  ck(sum(all(a!=p[a] for a in range(r)) for p in match)==dr(plus)*dr(minus))
  for _ in range(5):
   # given sign-restricted class assignment, signed charge times signed flow
   out=[rng.randrange(3) for a in range(r)];inn=[rng.randrange(3) for a in range(r)]
   for s in (-1,1):
    for j in range(3):
     signed=sum(signs[a]*s*((out[a]==j)-(inn[a]==j)) for a in range(r) if signs[a]==s)
     plain=sum((out[a]==j)-(inn[a]==j) for a in range(r) if signs[a]==s)
     ck(signed==plain)
# Fourier labels and single-shore Poisson isolation arithmetic
w=(-4,3);k=(7,-5)
det=lambda a,b:a[0]*b[1]-a[1]*b[0]
plus=lambda a,b:(a[0]+b[0],a[1]+b[1])
minus=lambda a:(-a[0],-a[1])
for s in (-1,1):
 a=tuple(s*i for i in w);b=tuple(s*i for i in k)
 ck(abs(det(a,b))==1)
 ck(abs(det(plus(a,b),minus(b)))==1)
 ck(plus(plus(a,b),minus(b))==a)
 ck(abs(det(a,minus(b)))==1)
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact Dyson pair, Gram, sign-class permutation and bracket-label controls; no native Brownian noncollision or asymptotic log-gap proof.')
