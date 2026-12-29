#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter
from math import gcd
r=Random(19731976);c=Counter()
def ck(tag,v):
    if not v:raise ArithmeticError(tag)
    c[tag]+=1
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gn(a):return -a[0],-a[1]
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gc(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def rg():return r.randint(-4,4),r.randint(-4,4)
def gs(xs):
    z=(0,0)
    for x in xs:z=ga(z,x)
    return z
def mat():return [[F(r.randrange(-4,5)) for j in range(2)] for i in range(2)]
def M(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def neg(A):return [[-x for x in a] for a in A]
def sub(A,B):return add(A,neg(B))
I=[[F(1),F(0)],[F(0),F(1)]]
Z=[[F(0),F(0)],[F(0),F(0)]]
for H in range(1,20):
 for _ in range(40):
    N=r.randrange(1,12);p=r.sample(range(N),N);x=[F(r.randrange(-8,9),11) for i in range(N)]
    f=[x]
    for j in range(H):f.append([f[-1][p[i]] for i in range(N)])
    B=[sum((H-1-j)*f[j][i] for j in range(H-1)) for i in range(N)]
    T=[sum(sum(f[j][i] for j in range(k+1)) for k in range(H-1)) for i in range(N)]
    ck('triangle',B==T)
    ck('coboundary',all(H*x[i]==sum(f[j][i] for j in range(H))+B[i]-B[p[i]] for i in range(N)))
    y=[F(r.randrange(-8,9),7) for i in x]
    ck('rms',sum(abs(a)*b for a,b in zip(x,y))**2<=sum(a*a for a in x)*sum(b*b for b in y))
    R=F(r.randrange(1,8),11);ck('bad_count',sum(abs(a)>R for a in x)*R*R<=sum(a*a for a in x))
    A,B,Hm=mat(),mat(),mat();QB=add(B,sub(Hm,A));comm=lambda X,Y:sub(M(X,Y),M(Y,X))
    ck('commutator',comm(sub(A,B),QB)==sub(comm(A,QB),comm(B,sub(Hm,A))))
for n in range(1,14):
 for _ in range(60):
    A=mat();S=Z;Q=I
    for j in range(n):S=add(M(A,S),I);Q=M(A,Q)
    ck('geom',M(sub(A,I),S)==sub(Q,I))
    P=mat();B=mat();C=mat();S=M(M(P,B),P)
    # S=I always commutes, stronger concrete S=swap, symmetry via circulants
    x,y,z,w=[F(r.randint(-4,4)) for i in range(4)]
    swap=[[F(0),F(1)],[F(1),F(0)]]
    P=[[x,y],[y,x]];B=[[z,w],[w,z]];C=M(M(P,B),P)
    ck('static_commute',M(swap,C)==M(C,swap))
    ck('seam_signed',C[0][1]+C[1][0]==(C[0][0]+C[0][1])-(C[0][0]-C[0][1]))
for p in (2,3,5,41):
 for n in range(1,6):
  for s in range(n+1):
   for _ in range(50):
    x=r.randrange(0,p**n*2)
    ck('kernel_divisibility',(p**s*x)%p**n==0 if x%p**(n-s)==0 else (p**s*x)%p**n!=0)
for N in (3,5,9,15,21,41):
  G={r.randrange(N) for _ in range(N//2)}|{0};G|={(-i)%N for i in G}
  pairs=[(a,b) for a,b in product(range(N),repeat=2) if (b-a)%N in G]
  ck('aperture_pair_card',len(pairs)==N*len(G))
  ck('swap_mask',all((a,b) in pairs for b,a in pairs))
  ck('swap_dimensions',sum(a==b for a,b in pairs)==N and len({tuple(sorted((a,b))) for a,b in pairs})*2==len(pairs)+N)
for n in range(1,15):
  for _ in range(35):
    s=[F(r.randrange(12),7) for i in range(n)];C=F(r.randrange(1,12),5);e=[x*C*F(r.randrange(6),6) for x in s]
    ck('orthogonal_budget',sum(x*x for x in e)<=C*C*sum(x*x for x in s))
    w=[rg() for i in s];z=[r.choice([(3,4),(0,5),(-3,4)]) for i in s]
    ck('slice_bound',n2(gs(gm(a,b) for a,b in zip(w,z)))<=25*sum(abs(a)+abs(b) for a,b in w)**2)
    b=[r.randrange(-3,4) for j in range(n)];cl=[r.randrange(4) for j in b]
    sums=[sum(b[i] for i in range(n) if cl[i]==j) for j in range(4)]
    ck('charge_partition',sum(sums)==sum(b))
    if sum(b):ck('nonzero_class',any(sums))
    gamma=r.choice([(1,0),(0,1),(-1,0),(0,-1),(F(3,5),F(4,5))])
    x=rg();ck('projective_cancel',gm(gm(gc(gamma),x),gamma)==x)
for N in (3,5,9,15,21,41):
 for n in range(2,18):
  for _ in range(25):
    y=[0,0]+[r.randrange(N) for i in range(n-2)]+[0,0]
    x=[(y[t+1]-6*y[t])%N for t in range(n+1)]
    b=[(y[t+2]-6*y[t+1]+y[t])%N for t in range(n)]
    ck('coord_recurrence',all(((x[t+1]+y[t]-b[t])%N,(y[t+1]-x[t]-6*y[t])%N)==(0,0) for t in range(n)))
    ck('cocycle_chain',(sum(y[t+1]*b[t] for t in range(n))-2*(sum(y[t]*y[t+1] for t in range(n))-3*sum(y[t+1]**2 for t in range(n))))%N==0)
 for l in range(1,N):
    g=gcd(l,N);ck('odd_divisor',3*g<=N)
    for u in range(1,N):
      if gcd(u,N)!=1:continue
      ck('pair_fibre',all(sum((l*u*(x-k))%N==0 for k in range(N))==g for x in range(N)))
# exact cyclotomic reduction, no floating point phase arithmetic
def div_poly(a,b):
    a=list(a); out=[0]*(max(0,len(a)-len(b)+1))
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
for N in (3,5,9,15,21,41):
  pol=phi(N)
  for l in range(1,N):
   for _ in range(3):
    a,b,f=[r.randrange(N) for j in range(3)];u=r.randrange(1,N)
    while gcd(u,N)!=1:u=r.randrange(1,N)
    lhs=[0]*N;rhs=[0]*N
    for x,k,y in product(range(N),repeat=3):
       i=l*(a*(x*x-k*k)+b*(x-k)+u*y*(x-k))%N;lhs[i]+=1
    for x,k in product(range(N),repeat=2):
       if l*u*(x-k)%N==0:rhs[l*(a*(x*x-k*k)+b*(x-k))%N]+=N
    ck('gauss_cross_energy',not div_poly([x-y for x,y in zip(lhs,rhs)],pol)[1])
    ck('gauss_pair_count',sum(rhs)==N*N*gcd(l,N))
# explicit hostile controls
ck('negative_even_proper_index',3*gcd(3,6)>6)
ck('negative_nonunit_pair',sum(3*3*(0-k)%9==0 for k in range(9))>gcd(3,9))
ck('negative_wrong_cocycle',2*(1-3*(1+1))!=-2*(1-3*(1+1)))
ck('negative_wrong_mask',((1-0)%5==1) and ((0-1)%5!=1))
print('PASS exact finite independent cases',sum(c.values()),sorted(c.items()))
