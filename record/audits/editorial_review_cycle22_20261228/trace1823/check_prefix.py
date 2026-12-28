#!/usr/bin/env python3
"""Independent exact finite controls for TRACE1823, not native semiclassical propagation."""
from fractions import Fraction as F
from random import Random
from itertools import product
from math import prod
R=Random(1823)
def req(x,msg):
 if not x:raise ArithmeticError(msg)
def dot(x,y):return sum((a*b for a,b in zip(x,y)),F(0))
def norm2(x):return dot(x,x)
def t(A):return tuple(zip(*A))
def mm(A,B):return tuple(tuple(dot(x,y) for y in zip(*B)) for x in A)
def mv(A,x):return tuple(dot(row,x) for row in A)
def add(A,B):return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def sub(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
def scale(c,A):return tuple(tuple(c*a for a in row) for row in A)
def eye(n):return tuple(tuple(F(int(i==j)) for j in range(n)) for i in range(n))
def diag(v):return tuple(tuple(F(v[i]) if i==j else F(0) for j in range(len(v))) for i in range(len(v)))
def zero(n,d):return tuple(tuple(F(0) for j in range(d)) for i in range(n))
def fnorm(A):return sum((norm2(x) for x in A),F(0))
def trace(A):return sum((A[i][i] for i in range(len(A))),F(0))
def power(A,n):
 if n<0:return power(t(A),-n)
 z=eye(len(A))
 for j in range(n):z=mm(A,z)
 return z
def givens(n,i,j,s):
 c=(1-s*s)/(1+s*s);b=2*s/(1+s*s)
 Z=[list(x) for x in eye(n)]
 Z[i][i]=Z[j][j]=c;Z[i][j]=-b;Z[j][i]=b
 return tuple(map(tuple,Z))
cases=0;prefixident=0;haar=0;framecases=0
for n in (4,5,6,7):
 for rep in range(24):
  Q=eye(n)
  for j in range(3):
   a,b=R.sample(range(2,n),2);Q=mm(givens(n,a,b,F(R.randrange(1,5),R.randrange(1,5))),Q)
  req(mm(t(Q),Q)==eye(n),'Q orthogonal')
  for r in range(3,n):
   P=diag([int(j<r) for j in range(n)]);Pi=diag([int(j<2) for j in range(n)]);I=eye(n)
   A=mm(mm(P,Q),P)
   d=R.randrange(1,r-1)
   ids=R.sample(range(2,r),d)
   X=tuple(tuple(F(int(i==j)) for j in ids) for i in range(n))
   req(mm(t(X),X)==eye(d),'isometry')
   # equal mixture of two different orthonormal bases, including genuinely nonorthogonal frame vectors
   U=eye(n)
   for j in range(3):
    a,b=R.sample(range(n),2);U=mm(givens(n,a,b,F(R.randrange(1,5),R.randrange(1,5))),U)
   frame=tuple(t(I))+tuple(t(U));weight=F(1,2)
   sumframe=zero(n,n)
   for z in frame:sumframe=add(sumframe,tuple(tuple(weight*a*b for b in z) for a in z))
   req(sumframe==I,'exact tight frame')
   for h in (0,1,2,3):
    m=2*h;V=[X]
    for k in range(m):V.append(mm(A,V[-1]))
    Y=mm(power(Q,h),X)
    D=[None]+[mm(mm(mm(power(Q,h-k),sub(I,P)),Q),V[k-1]) for k in range(1,m+1)]
    prefix=zero(n,d)
    for q in range(m+1):
     if q:prefix=add(prefix,D[q])
     req(Y==add(mm(power(Q,h-q),V[q]),prefix),'common-prefix exact identity')
     prefixident+=1
    loss=sum((fnorm(D[k]) for k in range(1,m+1)),F(0))
    req(loss==d-fnorm(V[m]),'exact total squared loss')
    eps=loss/d
    # arbitrary partition into retained centers and one witnessed exit date.
    classes=[None if R.randrange(4)==0 else R.randrange(m+1) for _ in frame]
    v=weight*classes.count(None);b=F(0);escaped=F(0);tail=F(0);partial=[F(0)]*(m+1)
    for z,q in zip(frame,classes):
     if q is None:continue
     bz=norm2(mv(P,mv(power(Q,q-h),z)));b+=weight*bz
     yz=norm2(mv(t(Y),z));escaped+=weight*yz
     first=norm2(mv(t(V[q]),mv(power(Q,q-h),z)))
     req(first<=bz,'witnessed-date term')
     zprefix=tuple(sum((mv(t(D[k]),z)[i] for k in range(1,q+1)),F(0)) for i in range(d))
     # prove each individual prefix by weighted Cauchy
     s=sum((norm2(mv(t(D[k]),z)) for k in range(1,q+1)),F(0))
     req(norm2(zprefix)<=q*s,'Cauchy prefix')
     req(yz<=2*bz+2*q*s,'escaped contribution')
     for k in range(1,q+1):
      partial[k]+=weight*norm2(mv(t(D[k]),z))
     framecases+=1
    req(all(partial[k]<=fnorm(D[k]) for k in range(1,m+1)),'positive prefix frame budget with no extra m')
    req(escaped<=2*b+2*m*sum(partial),'escaped sum')
    req(sum((weight*norm2(mv(t(Y),z)) for z in frame),F(0))==d,'frame trace')
    req(d<=v+2*b+2*m*eps*d,'first-exit rank inequality')
    # Arbitrary unit vector Y0; subtract fixed Haar projection without exterior cost.
    z0=frame[R.randrange(len(frame))]
    zcol=tuple((a,) for a in z0)
    x=mm(mm(P,sub(I,Pi)),zcol)
    for q in range(m+1):
     req(mm(mm(sub(I,P),power(Q,q)),mm(Pi,zcol))==zero(n,1),'fixed Haar gives zero exterior')
     req(mm(mm(sub(I,P),power(Q,q)),x)==mm(mm(sub(I,P),power(Q,q)),sub(zcol,mm(sub(I,P),zcol))),'Haar removal exact')
     haar+=1
    cases+=1
print('PASS nonorthogonal tight-frame first-exit cases',cases,'common-prefix identities',prefixident,'individual escaped-prefix checks',framecases,'Haar removal identities',haar)

# Exact Cauchy–Binet exterior product checks, not a native spectral test.
from itertools import combinations
def determinant(A):
 if not A:return F(1)
 if len(A)==1:return A[0][0]
 return sum(((-1)**j*A[0][j]*determinant(tuple(tuple(row[k] for k in range(len(A)) if k!=j) for row in A[1:])) for j in range(len(A))),F(0))
def wedge(A,k):
 inds=list(combinations(range(len(A)),k))
 return tuple(tuple(determinant(tuple(tuple(A[i][j] for j in J) for i in I)) for J in inds) for I in inds)
wedgechecks=0
for n in (2,3,4,5):
 for rep in range(14):
  A=tuple(tuple(F(R.randrange(-3,4),5) for j in range(n)) for i in range(n));B=tuple(tuple(F(R.randrange(-4,5),7) for j in range(n)) for i in range(n))
  for k in range(1,n+1):
   req(wedge(mm(A,B),k)==mm(wedge(A,k),wedge(B,k)),'exact exterior composition')
   wedgechecks+=1
print('PASS exact exterior composition identities',wedgechecks)
# Exact literal β > 1/D2, finite threshold arithmetic and capped pressure budget
beta=F(1,2)+F(1,10**160);Dmin=F(2)-F(1,10**244)
req(beta*Dmin>1,'full matching interval inside lower-only corridor')
for m in range(100):
 eps=F(1,8*(1+m));req(2*m*eps<F(1,4),'absorb m eps')
print('PASS exact threshold absorption and β D2 margin',101)
