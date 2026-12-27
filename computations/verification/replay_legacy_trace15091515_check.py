if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from itertools import product
n=0
def ck(v):
 global n
 assert v
 n+=1
# Prime-power subgroup exact divisor moment, scaled trace normalization.
for p in [3,5,7,41]:
 for k in range(1,4 if p<41 else 3):
  q=p**k
  ck(sum(F(gcd(t,q)**2,q**3) for t in range(q))==(1+F(1,p)*(1-F(1,q)))/q)
# Literal cat arithmetic, first lifting and determinant.
C=((3,-4),(-2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1));A=I
for j in range(5):A=mul(A,C)
D=tuple(tuple((A[i][j]-I[i][j])//41 for j in range(2)) for i in range(2))
ck(all(A[i][j]-I[i][j]==41*D[i][j] for i in range(2) for j in range(2)))
ck((D[0][0]*D[1][1]-D[0][1]*D[1][0])%41!=0)
# Gauge parity all representative parity classes, and two actual shifts.
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
for ell in product(range(-2,3),repeat=2):
 for v in product(range(-2,3),repeat=2):
  for h in [C,A]:
   nh=tuple(sum(h[i][j]*v[j] for j in range(2)) for i in range(2))
   ck((sig(ell,add(v,nh))+sig(nh,v))%2==0)
  ck((sig(ell,v)-ell[0]*v[1]-ell[1]*v[0])%2==0)
# exact exponents and certified contour slack via rational pi lower bound.
ck(F(501,1000)*F(355,100)+F(708,1000)*F(1,100)<F(1813,1000))
ck(F(708,1000)*(F(255,100)+F(1,100))<F(1813,1000))
ck(2*F(31415,10000)*F(105,100)>F(63,10)+40*F(175,100)*F(1,10**9)+F(100,10**18))
ck(F(47,100)+F(49,100)+F(143,200)>1+F(13,20))
ck(min(F(47,200)+F(49,100),F(47,100)+F(49,200))==F(143,200))
ck(min(F(47,200)+F(48,100),F(47,100)+F(48,200))==F(71,100))
ck(F(47,100)+F(48,100)+F(71,100)==F(166,100))
for q in range(3,201):
 ck((1+F(3,5))*(q-1)>q)
for q in range(402,1001):
 ck(F(1,200)*(q-1)-1>=F(1,400)*q)
print('exact guards:',n)
