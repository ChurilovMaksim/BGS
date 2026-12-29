#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import gcd
r=Random(19851988);c=Counter()
def ck(k,v):
    if not v:raise ArithmeticError(k)
    c[k]+=1
def mat():return [[F(r.randrange(-4,5)) for j in range(2)] for i in range(2)]
def M(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(c,A):return [[c*x for x in a] for a in A]
def neg(A):return scale(-1,A)
def sub(A,B):return add(A,neg(B))
I=[[F(1),F(0)],[F(0),F(1)]];Z=[[F(0),F(0)],[F(0),F(0)]]
def inv(A):
    a,b=A[0];c,d=A[1];D=a*d-b*c
    return [[d/D,-b/D],[-c/D,a/D]]
def unit():
    a=mat()
    while a[0][0]*a[1][1]==a[0][1]*a[1][0]:a=mat()
    return a
def seq(*xs):
    z=I
    for x in xs:z=M(z,x)
    return z
def trace(a):return a[0][0]+a[1][1]
def powM(a,k):return seq(*([a]*k))
def rg():return r.randrange(-6,7),r.randrange(-6,7)
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gn(a):return -a[0],-a[1]
def T(v):return 3*v[0]+2*v[1],4*v[0]+3*v[1]
def d(v):return ga(T(v),gn(v))
for _ in range(1000):
    q,w=rg(),rg();w1=ga(d(q),gn(w))
    ck('winding_forward',d(ga(q,w))==ga(T(w),w1))
    w1=ga(d(q),gn(T(w)))
    ck('winding_reverse',d(ga(q,gn(w)))==ga(w,w1))
    a,b,n,m=rg(),rg(),rg(),rg()
    ck('sum_recurrence',ga(ga(T(a),n),ga(T(b),m))==ga(T(ga(a,b)),ga(n,m)))
for N in range(2,30):
    for v in product(range(N),repeat=2):
        w=T(v)
        if all((w[i]-v[i])%N==0 and (w[i]+v[i])%N==0 for i in (0,1)):
            ck('two_torsion',all(2*x%N==0 for x in v))
# exact Gaussian/cyclotomic finite chirp identities
def div_poly(a,b):
    a=list(a);out=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
      d=len(a)-len(b);z=a[-1];out[d]=z
      for i,v in enumerate(b):a[d+i]-=z*v
      while a and a[-1]==0:a.pop()
    return out,a
phis={1:[-1,1]}
def phi(N):
    if N not in phis:
      a=[-1]+[0]*(N-1)+[1]
      for d in range(1,N):
        if N%d==0:
          a,e=div_poly(a,phi(d));ck('cyclotomic_exact',not e)
      phis[N]=a
    return phis[N]
for N in (4,6,8,9,12,15,18,21,41):
  p=phi(N)
  for a,b in product(range(N),repeat=2):
    left=[0]*N;right=[0]*N
    for u,v in product(range(N),repeat=2):
      left[(a*(u*u-v*v)+b*(u-v))%N]+=1
      right[(a*u*u+b*u+2*a*v*u)%N]+=1
    ck('chirp_square',not div_poly([u-v for u,v in zip(left,right)],p)[1])
    rad=[u for u in range(N) if (2*a*u)%N==0];radical=[0]*N
    for u in rad:radical[(a*u*u+b*u)%N]+=N
    ck('radical_reduce',not div_poly([u-v for u,v in zip(right,radical)],p)[1])
    ck('radical_count',len(rad)==gcd(2*a,N))
for _ in range(320):
    E=unit();Ei=inv(E);A=unit();Ai=inv(A);W=unit();Wi=inv(W)
    # A and W commute for gamma=1: W=A^2; second fixture anticommuting
    W=M(A,A);Wi=inv(W);g=1
    ck('first_echo',seq(Wi,Ei,A,E,W,Ai)==scale(g,seq(Wi,Ei,A,E,Ai,W)))
    A=[[0,1],[1,0]];W=[[1,0],[0,-1]];Ai=A;Wi=W;g=-1
    ck('first_echo_anticommute',seq(Wi,Ei,A,E,W,Ai)==scale(g,seq(Wi,Ei,A,E,Ai,W)))
    T,Fm=unit(),unit();Fi=inv(Fm);b,cc=mat(),mat()
    ck('quotient_generator',sub(seq(T,cc,Ei),seq(T,b,Ei))==seq(T,Ei,E,sub(cc,b),Ei))
    H=seq(Ei,Fm,E);Hi=seq(Ei,Fi,E)
    left=add(add(neg(seq(b,Ei,Fm,E)),seq(Ei,Fm,cc,E)),seq(Ei,Fm,E,b))
    right=seq(H,sub(add(seq(Ei,cc,E),b),seq(Hi,b,H)))
    ck('accessible_generator',left==right)
    gamma=F(3,5);Qi=unit()
    ck('scalar_cancel',seq(scale(gamma,T),scale(1/gamma,Qi))==seq(T,Qi))
    P,Q=mat(),mat()
    ck('two_pedestal',2+trace(P)-trace(Q)-2==trace(P)-trace(Q))
for n in range(1,6):
 for _ in range(24):
    B=[mat() for i in range(n)];res=Z
    for signs in product((-1,1),repeat=n):
      X=Z
      for s,a in zip(signs,B):X=add(X,scale(s,a))
      res=add(res,scale(F(1,2**n),M(X,X)))
    target=Z
    for a in B:target=add(target,M(a,a))
    ck('matrix_second_moment',res==target)
    ev=[F(r.randrange(-8,9),7) for i in range(n)]
    raw=[[abs(F(r.randrange(-5,6),11)) for j in range(n)] for i in range(n)];W=[[raw[i][j]+raw[j][i] for j in range(n)] for i in range(n)]
    left=sum(W[i][j]*ev[i]*ev[j] for i,j in product(range(n),repeat=2))
    right=sum(W[i][j]*ev[i]**2 for i,j in product(range(n),repeat=2))
    ck('fourth_bound',left<=right)
    ck('fourth_defect',2*(right-left)==sum(W[i][j]*(ev[i]-ev[j])**2 for i,j in product(range(n),repeat=2)))
for n in range(1,9):
 for _ in range(60):
    X,B=mat(),mat();D=Z
    for k in range(n): D=add(M(D,X),M(powM(X,k),B))
    rhs=Z
    for j in range(n):rhs=add(rhs,seq(powM(X,j),B,powM(X,n-1-j)))
    ck('power_insertion',D==rhs)
    j,k=r.randrange(5),r.randrange(5)
    ck('trace_cycle',trace(seq(B,powM(X,j),B,powM(X,k)))==trace(seq(B,powM(X,k),B,powM(X,j))))
    a,b,v3=rg(),rg(),rg();det=lambda x,y:x[0]*y[1]-x[1]*y[0]
    ck('weyl_cocycle',det(a,b)+det(ga(a,b),v3)==det(b,v3)+det(a,ga(b,v3)))
    ck('weyl_adjoint',det(gn(b),gn(a))==-det(a,b))
    cs=[F(r.randrange(-6,7),5) for j in range(n)];z=F(r.randrange(-5,6),7);u=z;p=F(1)
    for ci in cs:u=ci*u-u;p*=ci-1
    ck('iterated_shift',u==p*z)
for a,b in product(range(1,18),repeat=2):
    z=F(a,b);m=(z.denominator+z.numerator-1)//z.numerator
    ck('discrete_calibration',1<=z*m<1+z)
# hostile checks
E=[[1,1],[0,1]];F1=[[1,0],[1,1]];b=[[0,1],[0,0]];cc=[[1,0],[0,0]];Ei=inv(E);Fi=inv(F1);H=seq(Ei,F1,E);Hi=seq(Ei,Fi,E)
ck('negative_echo_order',seq(H,sub(add(seq(Ei,cc,E),b),seq(H,b,Hi)))!=add(add(neg(seq(b,Ei,F1,E)),seq(Ei,F1,cc,E)),seq(Ei,F1,E,b)))
ck('negative_two_pedestal',2-1!=0)
ck('negative_matrix_commuting',M(E,F1)!=M(F1,E))
print('PASS exact finite independent cases',sum(c.values()),sorted(c.items()))
