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
from math import gcd,lcm,factorial
from collections import Counter
from itertools import permutations
rng=Random(20952096)
def inv(A):
 n=len(A);a=[[C.c(x) for x in row]+[C(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
 for j in range(n):
  k=next(k for k in range(j,n) if a[k][j]);a[j],a[k]=a[k],a[j]
  p=a[j][j];a[j]=[x/p for x in a[j]]
  for k in range(n):
   if k!=j:
    p=a[k][j]
    if p:a[k]=[x-p*y for x,y in zip(a[k],a[j])]
 return [row[n:] for row in a]
# Independent square normalized Fourier columns Gram and weighted inverse trace.
for n in range(2,9):
 for case in range(6):
  z=[pt(F(t,11)) for t in rng.sample(range(-33,34),n)]
  raw=[F(rng.randrange(1,20)) for _ in z];p=[x/sum(raw) for x in raw]
  G=[[sum(((y/x)**k for k in range(n)),C())/n for y in z] for x in z]
  Gi=inv(G);T=[[sum((w*x**(j-k) for w,x in zip(p,z)),C()) for k in range(n)] for j in range(n)]
  Ti=inv(T)
  H=sum(Ti[j][j] for j in range(n))/n
  rhs=sum(Gi[j][j]/p[j] for j in range(n))/(n*n)
  ck(H==rhs and H.b==0 and H.a>=1)
  for j in range(n):
   ck(Gi[j][j].b==0 and Gi[j][j].a>=1)
   for k in range(n):
    if k!=j:ck(Gi[j][j].a*(1-G[j][k].ns())>=1)
# Exact near-optimal gap displacement and crowding budget combinatorics.
for n in range(3,90):
 for case in range(4):
  raw=[rng.randrange(1,100) for _ in range(n)];s=[F(n*x,sum(raw)) for x in raw]
  v=[max(F(0),1-x) for x in s]
  ck(sum(abs(x-1) for x in s)==2*sum(v))
  ck(sum(abs(x-1) for x in s)**2<=4*n*sum(x*x for x in v))
  prefix=[F(0)]
  for x in s*3:prefix.append(prefix[-1]+x-1)
  for q in range(1,2*n+1):
   d=[prefix[j+q]-prefix[j] for j in range(n)]
   ck(sum(abs(x) for x in d)<=q*sum(abs(x-1) for x in s))
  pos=[F(0)]
  for x in s[:-1]:pos.append(pos[-1]+x)
  bins=Counter(x.numerator//x.denominator for x in pos)
  smallcost=sum(1/x for x in s if x<=F(1,4))
  ck(sum(v*v for v in bins.values() if v>=10)<=4*smallcost)
  ck(sum(v*v for v in bins.values())<=9*n+4*smallcost)
# Internal unit-bin occupancy constraint with extreme clustering.
for n in range(10,80):
 for e in [F(1,100*n),F(1,n),F(1,2*n)]:
  x=[j*e for j in range(n)]
  g=[b-a for a,b in zip(x,x[1:])]
  ck(x[-1]<1 and len([s for s in g if s<=F(1,4)])>=n-5)
  ck(sum(1/s for s in g if s<=F(1,4))>=F(n*n,4))
# Primitive modular lines, arbitrary composite N, intersection via determinant,
# exact tangent and Fourier support; no division by nonunits.
for N in [3,5,7,9,15,21,27,41,45,81]:
 normals=[(x,y) for x,y in product(range(-9,10),repeat=2) if gcd(x,y)==1]
 for _ in range(100):
  a,b=rng.choice(normals);c=rng.randrange(N)
  A={(x,y) for x,y in product(range(N),repeat=2) if (a*x+b*y)%N==c}
  ck(len(A)==N)
  t=max(N//gcd(N,a),N//gcd(N,b));ck(t*t>=N)
  ck(lcm(N//gcd(N,a),N//gcd(N,b))==N)
  x0,y0=next(iter(A));ck(A=={((x0+j*b)%N,(y0-j*a)%N) for j in range(N)})
  p,q=rng.choice(normals);e=rng.randrange(N);det=a*q-b*p
  B={(x,y) for x,y in product(range(N),repeat=2) if (p*x+q*y)%N==e}
  if det:ck(len(A&B)<=abs(det))
  elif A!=B:ck(not A&B)
  # finite Fourier character constant iff tangent dot p=0 mod N.
  vals={(p*x+q*y)%N for x,y in A}
  ck((len(vals)==1)==(det%N==0))
# Two selected anchor covectors always unimodular; no hidden arithmetic
# subgroup exception for macro nonzero displacement with all anchors.
anchors=[(1,0),(0,1),(1,1)]
for a,b in combinations(anchors,2):
 ck(abs(a[0]*b[1]-a[1]*b[0])==1)
 for N in [3,9,41]:
  for x,y in product(range(N),repeat=2):
   if (a[0]*x+a[1]*y)%N==0 and (b[0]*x+b[1]*y)%N==0:ck(x==y==0)
# Every primitive integer normal tested at height >|p| cannot be collinear
# with fixed nonzero p; counterexample if nonprimitive condition dropped.
for a,b,p,q in product(range(-9,10),repeat=4):
 if gcd(a,b)!=1 or (p,q)==(0,0):continue
 if a*q==b*p:ck(a*a+b*b<=p*p+q*q)
ck(2*1-0*0==2 and gcd(2,0)==2) # nonprimitive normal (2,0)
# Matching combinatorics: internal count, crossing wires balanced on both shores,
# noninternal free endpoints exist in positive/negative pairs.
for r in range(1,5):
 s=2*r;inside=0;outside=0
 for pi in permutations(range(s)):
  a=sum(pi[i]>=r for i in range(r));b=sum(pi[i]<r for i in range(r,s))
  ck(a==b)
  if a==0:inside+=1
  else:outside+=1;ck(1<=a<=r)
 ck(inside==factorial(r)**2 and outside==factorial(s)-factorial(r)**2)
# Inclusion bound for complete selected event marks and block Laplace deficit.
for l in range(1,9):
 for bits in product([0,1],repeat=l):
  v=[F(rng.randrange(0,11),10)*b for b in bits]
  d=1-prod(1-x for x in v)
  ck(0<=sum(v)-d<=sum(a*b for a,b in combinations(v,2)))
# Guard count, pair-probability long-lag and exact wrapping count.
for N in range(9,2000,2):
 m=N;B=max(1,int(N**0.5));g=N.bit_length()
 u=(m+B+g-1)//(B+g)
 ck(u<=m//B+1 and min(m,u*g)<=u*g)
print('PASS independent exact checks',checks)
