#!/usr/bin/env python3
"""Independent exact arithmetic controls for TRACE1821; not an analytic Gibbs replay."""
from fractions import Fraction as F
from itertools import product
from dataclasses import dataclass
from math import isqrt
from random import Random
from collections import Counter, defaultdict
def req(ok, label):
    if not ok: raise RuntimeError(label)
@dataclass(frozen=True)
class Surd:
    a:F
    b:F
    D:int
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
        req(isqrt(self.D)**2!=self.D and self.D>0,'non-square positive discriminant')
    def coerce(self,o):
        if isinstance(o,Surd):req(self.D==o.D,'same field');return o
        return Surd(F(o),0,self.D)
    def __add__(self,o):
        o=self.coerce(o);return Surd(self.a+o.a,self.b+o.b,self.D)
    __radd__=__add__
    def __neg__(self):return Surd(-self.a,-self.b,self.D)
    def __sub__(self,o):return self+-self.coerce(o)
    def __rsub__(self,o):return self.coerce(o)+-self
    def __mul__(self,o):
        o=self.coerce(o)
        return Surd(self.a*o.a+self.D*self.b*o.b,self.a*o.b+self.b*o.a,self.D)
    __rmul__=__mul__
    def conj(self):return Surd(self.a,-self.b,self.D)
    def sgn(self):
        a,b=self.a,self.b
        if not a:return (b>0)-(b<0)
        if not b or (a>0)==(b>0):return (a>0)-(a<0)
        s=a*a-self.D*b*b
        return ((s>0)-(s<0))*((a>0)-(a<0))
    def __le__(self,o):return (self-self.coerce(o)).sgn()<=0
    def __lt__(self,o):return (self-self.coerce(o)).sgn()<0
    def __ge__(self,o):return (self-self.coerce(o)).sgn()>=0
    def __gt__(self,o):return (self-self.coerce(o)).sgn()>0
    def __abs__(self):return -self if self.sgn()<0 else self
    def __pow__(self,n):
        req(n>=0,'nonnegative exponent')
        r=self.coerce(1);a=self
        while n:
            if n%2:r=r*a
            n//=2;a=a*a
        return r
    def floor(self):
        # Start from any integer lower/upper bound; only exact sign comparisons.
        K=int(abs(self.a)+abs(self.b)*(isqrt(self.D)+1))+2
        lo,hi=-K,K
        while hi-lo>1:
            m=(hi+lo)//2
            if self.coerce(m)<=self:lo=m
            else:hi=m
        return lo
    def near(self):return (self+F(1,2)).floor()
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mm(A,B):return tuple(mv(tuple(zip(*B)),row) for row in A)
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def power(A,n):
    z=eye(len(A))
    for _ in range(n):z=mm(z,A)
    return z
def scale(a,x):return tuple(a*b for b in x)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def norm(x):return max(map(abs,x))
def mnorm(A):return max(sum(map(abs,row)) for row in A)
norms=net=0
for L in [((2,1),(1,1)),((4,-1),(1,0)),((6,-1),(1,0)),((7,-1),(1,0)),((3,-4),(-2,3))]:
 t=L[0][0]+L[1][1];D=t*t-4; lam=Surd(F(t,2),F(1,2),D); li=lam.conj()
 Linv=((L[1][1],-L[0][1]),(-L[1][0],L[0][0]))
 ps=tuple(tuple(Surd(F(i==j,2),F(t*int(i==j)-2*L[i][j],2*D),D) for j in range(2)) for i in range(2))
 pu=tuple(tuple(v.conj() for v in row) for row in ps)
 req(lam*li==Surd(1,0,D),'unit norm λ')
 req(mm(ps,ps)==ps and mm(pu,pu)==pu,'idempotence')
 req(mm(L,ps)==tuple(scale(li,row) for row in ps),'stable eigenrelation')
 req(mm(L,pu)==tuple(scale(lam,row) for row in pu),'unstable eigenrelation')
 req(mm(L,Linv)==eye(2),'inverse integrality')
 for m in product(range(-10,11),repeat=2):
    if m==(0,0):continue
    z=mv(ps,m)
    centered=sub(z,tuple(a.near() for a in z))
    req(any(a.sgn()!=0 for a in centered),'injective projection mod Z')
    for a in centered:
      if a.sgn()==0:continue
      aa=2*D*a;n=aa*aa.conj()
      req(aa.a.denominator==aa.b.denominator==1 and n.b==0 and n.a.denominator==1 and abs(n.a)>=1,'algebraic integer norm separation')
      req(1<=abs(2*D*a)*abs(2*D*a.conj()),'nonzero lower norm')
      norms+=1
 # Explicit fixed projection norms bound height and covering radius.
 C=mnorm(ps)+mnorm(pu)
 for den in (3,5,7):
  for x in product([F(i,den) for i in range(-(den//2),den//2+1)],repeat=2):
   for n in range(6):
    Ln=power(L,n);Lni=power(Linv,n)
    ss=mv(Lni,mv(ps,x));uu=scale(-1,mv(Ln,mv(pu,x)))
    a_s=tuple(a.near() for a in ss);a_u=tuple(a.near() for a in uu)
    e_s=sub(a_s,ss);e_u=sub(a_u,uu)
    req(norm(e_s)<=F(1,2) and norm(e_u)<=F(1,2),'exact nearest rounding')
    ms=mv(Ln,a_s);mu=mv(Lni,a_u);m=add(ms,mu)
    req(all(isinstance(a,int) for a in m),'rounded integer lift')
    err=sub(sub(mv(ps,ms),mv(pu,mu)),x)
    req(err==scale(li**n,sub(mv(ps,e_s),mv(pu,e_u))),'two-lift net identity')
    req(norm(m)<=2*C*(lam**n),'height bound')
    req(norm(err)<=C*(li**n),'covering bound')
    net+=1
 print('quadratic-field case',L,'D=',D,'exact PASS')
print('PASS exact nonzero coordinate norm checks',norms,'two-sided net identities',net)

# Rational rank-nullity identity for arbitrary integral A, B, active row selection.
def rref(A,k):
 a=[list(map(F,row)) for row in A];piv=[];r=0
 for j in range(k):
  p=next((i for i in range(r,len(a)) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];v=a[r][j];a[r]=[x/v for x in a[r]]
  for i in range(len(a)):
   if i!=r:
    v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[r])]
  piv.append(j);r+=1
 return a,piv
def rank(A,k):return len(rref(A,k)[1])
def null_basis(A,k):
 from math import lcm
 a,piv=rref(A,k);basis=[]
 for j in range(k):
  if j in piv:continue
  v=[F(0)]*k;v[j]=1
  for i,p in enumerate(piv):v[p]=-a[i][j]
  den=lcm(*(F(x).denominator for x in v))
  basis.append(tuple(int(x*den) for x in v))
 return basis
rng=Random(1821);cases=0
for k in range(1,8):
 for rep in range(120):
  A=tuple(tuple(rng.randint(-3,3) for _ in range(k)) for _ in range(rng.randint(0,k+1)))
  B=tuple(tuple(rng.randint(-3,3) for _ in range(k)) for _ in range(rng.randint(0,k+1)))
  V=null_basis(A,k);d=rank(A+B,k)-rank(A,k)
  cols=[];images=[]
  for v in V:
   req(mv(A,v)==(0,)*len(A),'integral kernel')
   u=mv(B,v)
   if rank(images+[u],len(B))>len(images):images.append(u);cols.append(v)
  req(len(cols)==d,'rank(B restricted to ker A)')
  req(rank(images,len(B))==d,'projected columns independent')
  cases+=1
print('PASS arbitrary integral A/B rank and vertical generator checks',cases)

# Finite cyclic model: Smith torsion split at sufficiently divisible grid.
# The identity component is represented by chosen integer kernel columns V,
# and its projected subgroup may collapse otherwise disconnected components.
examples=[
 (6,((2,2),),((1,0),),((1,-1),),1),
 (6,((2,2),),((1,1),),((1,-1),),2),
 (6,((2,0),),((1,0),(0,1)),((0,1),),2),
 (6,((2,0),(0,3)),((1,0),),(),2),
 (6,((2,0),(0,3)),((2,0),(0,3)),(),1),
 (6,(),((1,1,-1),),((1,0,0),(0,1,0),(0,0,1)),1),
]
cnt=0
for q,A,B,V,ncosets in examples:
 k=len(B[0]);ker=[x for x in product(range(q),repeat=k) if all(y%q==0 for y in mv(A,x))]
 image={tuple(v%q for v in mv(B,x)) for x in ker}
 directions={tuple(sum(c*mv(B,v)[i] for c,v in zip(m,V))%q for i in range(len(B))) for m in product(range(q),repeat=len(V))}
 # Every actual projected vertical direction belongs to the kernel image.
 req(directions<=image,'vertical image subgroup included')
 cosets={frozenset(tuple((y+v)%q for y,v in zip(z,u)) for u in directions) for z in image}
 req(len(cosets)==ncosets,'component collapse/split')
 req(sum(map(len,cosets))==len(image),'disjoint cosets')
 cnt+=len(ker)
print('PASS disconnected/collapsed cyclic-model fibre points',cnt,'examples',len(examples))

# Exact finite disintegration RN inequality and component mass budget.
# Arbitrary deliberately singular factor model on Z_12: A(x)=2x1, B identity.
# x1 in {u,u+6}; vertical direction shifts x2; second component may have zero mass.
q=12
weights={}
for x,y in product(range(q),repeat=2):
 w=(x%4+1)*(y%3+1) if x<6 or x%2==0 else 0
 weights[x,y]=F(w)
count=0
for m in range(q):
 K=F(3) # every positive weight ratio within each vertical orbit is ≤3
 for t in range(q):
  fibre=[(x,y) for x,y in weights if (2*x)%q==t]
  p=sum(weights[z] for z in fibre)
  if p==0:continue
  for z in fibre:
   x,y=z; v=weights[x,y]/p; vshift=weights[x,(y-m)%q]/p
   req(v/K<=vshift<=K*v,'conditional RN on exact factor')
   count+=1
print('PASS exact finite conditional comparison (zero components allowed)',count)
