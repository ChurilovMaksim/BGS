"""Independent exact finite checks on the reciprocal-weight proof interfaces."""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import Counter
import random
def need(x):
 if not x:raise ValueError('finite identity failed')
cnt=Counter();rng=random.Random(20692070)
def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
def cmul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def norm(a):return a[0]*a[0]+a[1]*a[1]
Z=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
for _ in range(300):
 n=rng.randrange(1,15); mass=[F(rng.randrange(1,25),rng.randrange(1,8)) for i in range(n)]
 mass=[x/sum(mass) for x in mass];sites=[rng.randrange(4) for i in range(n)]
 atom=[sum(mass[i] for i in range(n) if sites[i]==z) for z in range(4)]
 # rational discrete Fourier expansion of Fejér square including coincident labels
 for r in range(2,18):
  m=[]
  for k in range(r):
   z=(F(0),F(0))
   for j,p in enumerate(atom):z=cadd(z,tuple(p*v for v in Z[j*k%4]))
   m.append(z)
  one=F(r+2*sum((r-j)*norm(m[j]) for j in range(1,r)),r*r)
  two=F(0)
  for j,k in product(range(4),repeat=2):
   v=(F(0),F(0))
   for h in range(r):v=cadd(v,Z[(j-k)*h%4])
   two+=atom[j]*atom[k]*norm(v)/r**2
  need(one==two and max(atom)**2<=one<=1)
  cnt['fejer']+=1
# Uniform bounded variance inequality on rational data distributions:
# |VarX-VarY| <= |second moment diff|+2|first moment diff|.
for _ in range(20000):
 a,b=([F(rng.randrange(0,101),100) for k in range(5)] for i in range(2))
 A=sum(a)/5;B=sum(b)/5;Qa=sum(x*x for x in a)/5;Qb=sum(x*x for x in b)/5
 need(abs((Qa-A*A)-(Qb-B*B))<=abs(Qa-Qb)+2*abs(A-B))
 cnt['variance']+=1
# Tail lower-bound split for all t,q on rational grids; use positive powers via monotonicity.
for d in range(2,31):
 for e in range(1,d):
  t=F(e*e,d*d);sqrt=F(e,d)
  for h in range(1,e):
   q=F(h,d)
   need(q<sqrt and min(F(1),q/t)>=q/sqrt)
   cnt['tail_split']+=1
# Reciprocal gamma normalizing scale algebra for a=1/2, use square weights.
for _ in range(1000):
 v=[rng.randrange(1,50) for i in range(rng.randrange(1,12))]
 mass=[F(x*x,sum(y*y for y in v)) for x in v]
 scale=F(sum(v)**2,sum(x*x for x in v)); q=[p/scale for p in mass]
 need(sum(F(x,sum(v)) for x in v)==1)
 need(all(q[i]==F(v[i],sum(v))**2 for i in range(len(v))))
 cnt['shape_half']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
