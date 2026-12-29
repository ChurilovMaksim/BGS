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
def solve(A,b):
 n=len(b);a=[[C.c(x) for x in row]+[C.c(y)] for row,y in zip(A,b)];d=C(1)
 for j in range(n):
  k=next((k for k in range(j,n) if a[k][j]),None)
  if k is None:raise RuntimeError('singular')
  if k!=j:a[k],a[j]=a[j],a[k];d=-d
  p=a[j][j];d=d*p;a[j]=[x/p for x in a[j]]
  for k in range(n):
   if k!=j:
    p=a[k][j]
    if p:a[k]=[x-p*y for x,y in zip(a[k],a[j])]
 return [row[-1] for row in a],d
def mom(z,w,j):return sum((p*x**j for p,x in zip(w,z)),C())
def gram(z,w,k):return [[mom(z,w,l-j) for l in range(k)] for j in range(k)]
def alpha(z,w,k):
 if k==len(z)-1:return -prod((-x for x in z),start=C(1)).conj()
 c,_=solve(gram(z,w,k+1),[-mom(z,w,k+1-j) for j in range(k+1)])
 return -c[0].conj()
def dp(z,w,k):
 if not k:return C(1)
 return solve(gram(z,w,k),[0]*k)[1]
rng=Random(20672068)
# Independent exact circle-node Gram orthogonalization, duality and norms.
wrong=0
for n in range(2,8):
 for r in range(5):
  z=[pt(F(t,7)) for t in rng.sample(range(-18,19),n)]
  w=[F(rng.randint(1,19)) for _ in z]
  pp=prod((-x for x in z),start=C(1))
  ds=[prod(((x-y).ns() for y in z if y!=x)) for x in z]
  v=[1/(p*d) for p,d in zip(w,ds)]
  for j in range(n+1):
   ck(dp(z,w,n-j)==dp(z,w,n)*dp(z,v,j))
   # Independently subset Vandermonde determinants:
   ed=sum((prod(w[i] for i in I)*prod((z[i]-z[j]).ns() for i,j in combinations(I,2)) for I in combinations(range(n),j)),F(0))
   ck(dp(z,w,j)==ed)
  for k in range(n-1):
   a=alpha(z,w,n-k-2);b=alpha(z,v,k)
   ck(a==pp.conj()*b.conj())
   ck(a.ns()==b.ns())
   if a!=pp*b.conj():wrong+=1
  ck(alpha(z,w,n-1)==alpha(z,v,n-1))
  u=[1/(p*d) for p,d in zip(v,ds)]
  ck(u==w)
  ck(alpha(z,w,n-2)==pp.conj()*mom(z,v,1)/sum(v))
ck(wrong>0)
# Odd half-prefix: positive exact competing weights at a rational rotation
# near identity, no common nodes, moments all identical.
for n in [3,5,7,9]:
 K=n//2
 for r in range(7):
  z=[pt(F(t,11)) for t in rng.sample(range(-21,22),n)]
  p=[F(1,n)]*n
  for h in [10**(-3),10**(-5)]: # exact decimal conversion below
   R=pt(F(str(h))); zz=[R*x for x in z]
   rows=lambda nodes:[[x**j for x in nodes] for j in range(-K,K+1)]
   q,_=solve(rows(zz),[mom(z,p,j) for j in range(-K,K+1)])
   if all(x.b==0 and x.a>0 for x in q):break
  ck(all(x.b==0 and x.a>0 for x in q))
  ck(all(x!=y for x,y in product(z,zz)))
  ck(sum(q,C())==1)
  for j in range(-K,K+1):ck(mom(zz,q,j)==mom(z,p,j))
# Explicit non-antipodal pair ambiguity at K=1: intersection of two
# rotated chords, positive rational weights. Circle chord midpoint geometry.
z=[C(1),C(0,1)]; R=pt(F(1,7)); zz=[R*x for x in z]
# Solve normalized p and q in equality in real and imaginary coordinates.
A=[[z[0].a-z[1].a, -(zz[0].a-zz[1].a)],[z[0].b-z[1].b,-(zz[0].b-zz[1].b)]]
s,_=solve(A,[zz[1].a-z[1].a,zz[1].b-z[1].b])
p=[s[0],1-s[0]];q=[s[1],1-s[1]]
ck(all(x.b==0 and 0<x.a<1 for x in p+q));ck(mom(z,p,1)==mom(zz,q,1))
# Dimension budgets for general union, including finite intersection and
# insufficient regular critical zero alternating sum.
for N in range(2,160):
 K=N//2+1;D=2*K+1
 ck(D>=N+2)
 for M in range(1,N+1):
  ck(N+M-min(N+M,D)<=N-2)
  for r in range(min(M,N-1)+1):
   t=N+M-min(N+M-r,D)
   ck(t==max(r,N+M-D) and t<=N-1)
 if N%2:ck(2*(N//2)+1==N)
 else:ck(2*(N//2)+1==N+1)
# Adaptive entropy truncation exact budgets; no maximal-p assumption.
for n in range(2,130):
 for H in [F(1),F(17,3),F(201)]:
  w=[F(i*i+1) for i in range(n)];p=[x/sum(w) for x in w]
  T=[H/x for x in p]
  ck(sum(1/t for t in T)==1/H)
  ck(sum(x*x*t for x,t in zip(p,T))==H)
print('PASS exact independent checks',checks,'wrong mirror phase exposed',wrong)
