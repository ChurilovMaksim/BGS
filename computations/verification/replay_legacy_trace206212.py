if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from math import isqrt,gcd
from itertools import product
from random import Random
from collections import Counter
import numpy as np
from sympy import Poly,cyclotomic_poly,symbols
rng=Random(206212)
X=[1];Y=[0]
for j in range(1,601):X.append(3*X[-1]+8*Y[-1]);Y.append(X[-2]+3*Y[-1])
def h(m):return isqrt((X[m]-1)//2)
count=0
for m in range(5,600,2):
 if m%3==0:continue
 hh=h(m);yp=Y[m]//hh;assert hh*hh+1==2*yp*yp and yp%2
 for s in [1,-1]:
  nu=(-s*pow(196,-1,hh))%hh
  if nu%2==0:nu+=hh
  k=(196*nu+s)//hh;assert (196*nu+s)==k*hh and k%2
  kap=(-k*yp)%8;assert kap%2
  for b in range(8):
   c=Counter((kap*t*t-b*t)%8 for t in range(8))
   # exact square norm (cos integer terms and sqrt2 coefficient)
   D=Counter()
   for i,x in c.items():
    for j,y in c.items():D[(i-j)%8]+=x*y
   assert D[1]+D[7]==D[3]+D[5] and D[0]-D[4]==(16 if b%2==0 else 0)
   count+=1
print('kappa Gauss boxes',count)
def phase49(m,s,n):
 hh=h(m);yp=Y[m]//hh
 nu=(-s*pow(196,-1,hh))%hh
 if nu%2==0:nu+=hh
 k=(196*nu+s)//hh; kap=(-k*yp)%8
 P=sum((yp*X[abs(i-j)]-2*hh*Y[abs(i-j)])*n[i]*n[j] for i in range(m) for j in range(m))
 li=32;gam=(-s*38)%49;inv2=25
 def finitephase(n):
  acc=0
  for nn in n:acc=(li*(acc+nn))%49
  sig0=acc*pow(1-pow(li,m,49),-1,49)%49
  sig=sig0;B=0
  for nn in n:B+=nn*sig+inv2*nn*nn;sig=li*(sig+nn)%49
  assert sig==sig0
  return B%49
 Z=finitephase(n); assert finitephase(n[::-1])==Z
 direct=F(-nu*P,2*hh)
 new=F(s*P,392*hh)+F(kap*sum(n)**2,8)+F(gam*Z,49)
 assert (direct-new).denominator==1,(m,s,n,direct-new)
 return True
cnt=0
for m in [5,7,11,13,17,19,23,31]:
 for s in [-1,1]:
  for _ in range(60):phase49(m,s,[rng.randrange(-12,13) for j in range(m)]);cnt+=1
print('49-state exact total phase and reversal boxes',cnt)
# nsw divisibility and compositeness
def NSW(m):
 a,b=1,0
 for _ in range(m):a,b=a+2*b,a+b
 return a
cnt=0
for m in range(1,150,2):
 hm=NSW(m)
 for d in range(1,m+1,2):
  if m%d==0:assert hm%NSW(d)==0;cnt+=1
print('NSW divisibility',cnt)
# per-member Gauss exact cyclic polynomial checks with sparse W
z=symbols('z')
cnt=0
for d in [7,23,41,49,287]:
 phi=Poly(cyclotomic_poly(d,z),z)
 gamma=[(u,v) for u,v in product(range(d),repeat=2)]
 # exact sparse integer weights, includes signs
 W=[((1,2),3),((d-1,1),-2),((0,0),5),((3,d-2),-7)]
 for t in [1,2,d-1]:
  if gcd(t,d)>1:continue
  ti=pow(t,-1,d)
  norm=lambda a:(a[0]*a[0]-2*a[1]*a[1])%d
  tr=lambda a,b:(2*a[0]*b[0]+4*a[1]*b[1])%d
  G=Counter((-t*norm(g))%d for g in gamma)
  # confirm squared modulus via convolution and cyclotomic reduction
  GG=Counter()
  for i,x in G.items():
   for j,y in G.items():GG[(i-j)%d]+=x*y
  rem=Poly.from_dict({(i,):x for i,x in GG.items()},z).rem(phi)
  assert rem.as_expr()==d*d
  coeff=Counter()
  for b in gamma:
   q=ti*norm(b)
   for a,w in W:coeff[(q+tr(a,b))%d]+=w
  # full inversion using phase completed square; all operations exact in Z[z]/(z^d-1)
  out=Counter()
  for i,x in G.items():
   for j,y in coeff.items():out[(i+j)%d]+=x*y
  for a,w in W:out[(-t*norm(a))%d]-=d*d*w
  assert Poly.from_dict({(i,):x for i,x in out.items()},z).rem(phi).is_zero
  # direct completing-square identity for selected beta
  for b in [(1,2),(d-1,d-2),(0,0),(3,5)]:
   Gt=Counter((-t*norm(g)-tr(b,g))%d for g in gamma)
   shifted=Counter({(i+ti*norm(b))%d:x for i,x in G.items()})
   assert Gt==shifted
  cnt+=1
print('Gauss/finite Fourier exact cyclotomic boxes',cnt)
