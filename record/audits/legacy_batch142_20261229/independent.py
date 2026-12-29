#!/usr/bin/env python3
"""Independent exact algebraic controls for scoped claims, no physical asymptotic inference."""
from fractions import Fraction as F
import itertools as it, math, random
import sympy as s
def ck(x):
 if not x:raise RuntimeError('exact control failed')
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
I=((1,0),(0,1));L=((3,-4),(-2,3));Li=((3,4),(2,3));C=((1,-2),(-1,1));R=((1,0),(0,-1))
def powm(A,n):
 T=I
 for _ in range(n):T=mm(T,A)
 return T
def lp(n):return powm(L,n) if n>=0 else powm(Li,-n)
def act(A,x,n):return tuple(sum(a*b for a,b in zip(row,x))%n for row in A)
def plus(a,b,n):return tuple((x+y)%n for x,y in zip(a,b))
def minus(a,b,n):return tuple((x-y)%n for x,y in zip(a,b))
ck(mm(C,C)==L and mm(mm(R,L),R)==Li)
# Independent affine reversal identity, rerooting with arbitrary affine shift; half-time relation exact for odd/even moduli.
ct=0;hct=0
for n in [3,5,7,9,11,17]:
 for m in range(2,14):
  h=m//2
  for x in it.product(range(n),repeat=2):
   if act(lp(m),x,n)!=x:continue
   for B0 in [R,mm(C,R),tuple(tuple(-v for v in row) for row in R)]:
    for a in [-3,0,2]:
      B=mm(lp(a),B0);v=minus(x,act(B,x,n),n)
      k=-(a//2);xp=act(lp(k),x,n);vp=act(lp(k),v,n);Bp=mm(lp(a+2*k),B0)
      ck(xp==plus(act(Bp,xp,n),vp,n))
      for j in range(h):
       ck(act(lp(-j),x,n)==plus(act(B,act(lp(j),x,n),n),act(lp(-j),v,n),n));ct+=1
   for B in [C,tuple(tuple(-v for v in row) for row in I)]:
    v=minus(act(lp(h),x,n), act(B,x,n),n)
    for j in range(h):
      ck(act(lp(h+j),x,n)==plus(act(B,act(lp(j),x,n),n),act(lp(j),v,n),n));hct+=1
print('exact modular affine reversal / half screw:',ct,hct)
# Endpoints and weighted sparse entropy polynomial via integer binomial and exact generating polynomial evaluations.
for m in range(2,1000):
 h=m//2;A=set(range(h));B={(-j)%m for j in range(h)};C1=set(range(h,2*h))
 ck(len(A&B)==1 and len(set(range(m))-(A|B))<=2)
 ck(len(A&C1)==0 and len(set(range(m))-(A|C1))<=1)
print('exact parity endpoint counts:',998)
cnt=0
for h in range(1,80):
 for k in range(h//2+1):
  for K in [2,5,11]:
   # For t=k/h, binomial entropy rearranged as exact rational probability bound, including k=0.
   if k:
    t=F(k,h);u=math.comb(h,k)*t**k*(1-t)**(h-k);ck(u<=1)
    # Compare all j<=k to same tilt; sum upper via generating polynomial.
    ck(sum(math.comb(h,j)*K**j for j in range(k+1))*t**k*(1-t)**(h-k)<=K**k)
   else:ck(math.comb(h,k)==1)
   cnt+=1
print('exact weighted sparse bad-set entropy controls:',cnt)
# Real separation center gap from arbitrary complex Fourier values, exact Gaussian rational arithmetic.
rng=random.Random(1951);ct=0
for _ in range(400):
 z=s.Rational(rng.randrange(-9,10),10)+s.I*s.Rational(rng.randrange(-9,10),10)
 w=s.Rational(rng.randrange(-9,10),10)+s.I*s.Rational(rng.randrange(-9,10),10)
 phase=[1,s.I,-1,-s.I][rng.randrange(4)];D=z-phase*w
 ck(s.expand(s.re(s.conjugate(D)*z)-s.re(s.conjugate(D)*phase*w)-(D*s.conjugate(D)))==0);ct+=1
print('exact Fourier midpoint separation:',ct)
# Rational stationary weight integral and unfolded lattice separation (dimensionless jitter crude rational outer bounds).
t=s.symbols('t');w=16*(1-4*t)**2;ck(2*s.integrate(w,(t,0,s.Rational(1,4)))==s.Rational(8,3))
ck(16-s.Rational(8,3)==s.Rational(40,3))
ct=0
for n in range(31,500,2):
 d=3*n//2
 # unfolded jitter ≤1/n per phase; root spacing n/d≥2/3.
 ck(2*F(1,n)<F(1,4) and F(n,d)-2*F(1,n)>F(5,12))
 # exact circle root index gap, scaled phase bounds using π>3
 ck(F(6,d)>F(2,n*n));ck(2*d<=3*n);ct+=1
print('exact rounded phase lattice/jitter bounds and stationary pedestal:',ct)
# Independent finite static Schur graph with rational nonflat orthogonal matrix.
ct=0
for n in range(4,9):
 for r in range(1,n-1):
  V=s.eye(n)
  for j in range(3):
   v=s.Matrix([rng.randrange(1,9) for _ in range(n)]);V=V*(s.eye(n)-2*v*v.T/(v.T*v)[0])
  A=V[:r,:r];B=V[:r,r:];C0=V[r:,:r];D=V[r:,r:];Z=s.eye(r)-A
  if Z.det()==0:continue
  X=Z.inv()*B;S=D+C0*X
  ck(V*s.Matrix.vstack(X,s.eye(n-r))==s.Matrix.vstack(X,S))
  ck(S.T*S==s.eye(n-r))
  ck(len((V-s.eye(n)).nullspace())==len((S-s.eye(n-r)).nullspace()));ct+=1
print('exact rational static graph fixed multiplicity and unitarity:',ct)
# Actual algebra of commutator and centered singular gap on rational finite nonnative orthogonal reflection.
ct=0
for n in [3,5,7,9]:
 U=s.eye(n)-s.Rational(2,n)*s.ones(n); P=U.multiply_elementwise(U);rho=abs(1-s.Rational(4,n))
 for _ in range(20):
  d=[rng.choice([1,-1,s.I,-s.I]) for j in range(n)];D=s.diag(*d);avg=s.sympify(sum(d))/n
  norm=lambda A:s.expand(s.trace(A.conjugate().T*A)/n)
  comm=norm(D*U-U*D);direct=s.expand(sum((d[i]-d[j])*s.conjugate(d[i]-d[j])*P[i,j] for i,j in it.product(range(n),repeat=2))/n)
  ck(comm==direct);ck(comm>=2*(1-rho)*norm(D-avg*s.eye(n)));ct+=1
  # Compare exact scalar line to scalar circle distances as function of b²; inequality for b in [0,1].
for i in range(101):
 b=F(i,100);ck(2*(1-b)<=2*(1-b*b))
print('exact complex commutator/rho and scalar line/circle controls:',ct,101)
print('PASS: scoped finite constituent tests; no native W6 phase or deterministic BGS evaluation')
