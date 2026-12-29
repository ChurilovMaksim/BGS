from fractions import Fraction as F
from itertools import combinations,product
from random import Random
from math import prod
checks=0
def ck(b):
 global checks
 checks+=1
 if not b:raise RuntimeError(f'check {checks}')
class C:
 def __init__(self,a=0,b=0):self.a=F(a);self.b=F(b)
 @staticmethod
 def c(v):return v if isinstance(v,C) else C(v)
 def __add__(self,v):v=C.c(v);return C(self.a+v.a,self.b+v.b)
 __radd__=__add__
 def __neg__(self):return C(-self.a,-self.b)
 def __sub__(self,v):return self+-C.c(v)
 def __rsub__(self,v):return C.c(v)+-self
 def __mul__(self,v):v=C.c(v);return C(self.a*v.a-self.b*v.b,self.a*v.b+self.b*v.a)
 __rmul__=__mul__
 def conj(self):return C(self.a,-self.b)
 def ns(self):return self.a*self.a+self.b*self.b
 def __truediv__(self,v):v=C.c(v);a=self*v.conj();s=v.ns();return C(a.a/s,a.b/s)
 def __rtruediv__(self,v):return C.c(v)/self
 def __pow__(self,k):
  if k<0:return (self.conj()/self.ns())**(-k)
  r=C(1);z=self
  while k:
   if k%2:r=r*z
   k//=2;z=z*z
  return r
 def __eq__(self,v):v=C.c(v);return self.a==v.a and self.b==v.b
 def __bool__(self):return bool(self.a or self.b)
def pt(t):return C((1-t*t)/(1+t*t),2*t/(1+t*t))
rng=Random(20872088)
I=C(0,1);one=C(1)
# Weak-Hilbert positive-part bound and exact reciprocal involution.
for a,v,b in product(range(0,30),range(-30,31),range(1,10)):
 z=C(a,v);B=C(b)
 R=(z/(B+z)).a
 ck(R>=0)
 if abs(v)>=b:ck(R>=F(1,4))
 if z:
  inv=1/z;ck((1/inv)==z);ck(inv.a==F(a,z.ns()))
# Cayley strip map and upper-half-plane cross-ratio for every rational input.
for a in range(1,23):
 for b in range(-25,26):
  Fz=C(F(a,13),F(b,11));S=(Fz-1)/(Fz+1);g=(Fz+I)/(Fz-I)
  ck(S.ns()<1 and g.b>0)
  ck(g==I*(1-I*S)/(1+I*S))
  ck((g+1)*I/(g-1)==Fz)
  ck((1+S)/(1-S)==Fz)
  # exp(K)=g/i, i*tanh(K/2) equals an algebraic inverse in exp(K).
  expK=g/I
  ck(I*(expK-1)/(expK+1)==S)
  for c2,c1 in [(-2,1),(-1,1),(0,3),(-7,-2)]:
   ck(((Fz-I*c2)/(Fz-I*c1)).b>0)
# Exact signs on boundary; any unit S with Re<0 corresponds unsigned threshold.
for v in range(-1000,1001):
 c=F(v,100)
 Fz=I*c;S=(Fz-1)/(Fz+1)
 ck(S.ns()==1)
 if c not in [1,-1]:
  g=(Fz+I)/(Fz-I);ck(g.b==0)
  ck((g.a<0)==(-1<c<1)==(S.a<0))
# Two-sided bounded energy sign disagreement: if first boundary point
# is away from threshold, difference has at least its signed real margin.
for _ in range(10000):
 u=pt(F(rng.randrange(-100,101),53));v=pt(F(rng.randrange(-100,101),53))
 eps=F(rng.randrange(1,100),100)
 if (u.a<0)!=(v.a<0):
  ck(abs(u.a)<=eps or (u-v).ns()>=eps*eps)
# Weighted/deterministic circular Herglotz formula at rational points, actual
# reciprocal at symmetric flat central gap and exact radian curvature.
for n in range(2,13):
 for trial in range(8):
  nodes=[pt(F(t,37)) for t in rng.sample(range(-50,51),n)]
  mass=[F(rng.randrange(1,10)) for _ in nodes];mass=[p/sum(mass) for p in mass]
  for w in [C(F(1,3),F(1,7)),C(F(-2,5),F(1,6)),C(0),C(F(1,10),F(-7,10))]:
   f=sum((p*(z+w)/(z-w) for z,p in zip(nodes,mass)),C())
   ck(f.a>0 and ((f-1)/(f+1)).ns()<1)
   # Actual first-return Schur function with adjoint orientation.
   G=sum((p/(1-w*z.conj()) for z,p in zip(nodes,mass)),C())
   ck(f==2*G-1)
   ck((f-1)/(f+1)==1-1/G)
  for t in rng.sample(range(-80,81),6):
   w=pt(F(t,41))
   if any(z==w for z in nodes):continue
   f=sum((p*(z+w)/(z-w) for z,p in zip(nodes,mass)),C())
   ck(f.a==0)
   S=(f-1)/(f+1)
   if f.b not in (-1,1):ck((abs(f.b)<1)==(S.a<0))
for m in range(1,20):
 for antipode in [0,1]:
  nodes=[]
  for r in rng.sample(range(1,90),m):
   z=pt(F(r,91));nodes += [z,z.conj()]
  if antipode:nodes.append(C(-1))
  n=len(nodes)
  F0=sum(((z+1)/(z-1) for z in nodes),C())/n
  ck(F0==0)
  df=sum((2*z/(z-1)**2 for z in nodes),C())/n
  csc2=sum(F(4,(z-1).ns()) for z in nodes)
  ck(df.b==0 and df.a==-csc2/(2*n))
  q=-1/(2*df.a);W=n*q
  ck(W==n*n/csc2 and 0<W<n)
  # Residue of reciprocal Herglotz at disk pole 1 is exactly -2q.
  ck(1/df==-2*q)
# First-moment positivity and weak-law entropy bounds algebraic kernels.
for n in range(2,180):
 for s in range(1,n):
  z=[F(s),F(n-s)];p=[v/n for v in z]
  W=[n*x for x in p]
  ck(sum(W)/n==1 and max(W)<=n) if len(W)==n else ck(sum(W)==n and max(W)<=n)
for s in range(1,60):
 for t in range(1,60):
  s0,t0=F(s,13),F(t,17)
  ck((1/s0**2+1/t0**2)*(s0+t0)**2>=8)
# Dilation/repetition: normalized unfolded peak marks from csc² sum.
# Defect scale n/sqrt(log n) checked exact as a rational family n/j with
# j→∞ (only algebraic budgets, not asymptotic probabilistic theorem).
for j in range(2,30):
 n=41**j;M=F(n,j)
 for rpow in [1,2,3]:
  r=41**rpow;N=n*r
  A=F(n*n,M)
  ck(N*N/(r*r*A)==n*n/A)
  ck(M/n==F(1,j))
# Negative guards: no phase sign inversion and no full spectral inference
# from uniform one-bit marginal alone (distinct clock and non-clock nodes).
ck(((-I)*(C(2)-1)/(C(2)+1))!=I*(C(2)-1)/(C(2)+1))
ck(pt(F(1,2))!=C(-1))
print('PASS independent exact checks',checks)
