#!/usr/bin/env python3
"""Exact arithmetic controls TRACE107–110, no analytic physical limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import product
from math import gcd,prod
import sympy as s
I=s.I
# 107 Pell identity and shortest alias via exhaustive small boxes and exact factorization.
x,y=1,0
C=s.Matrix([[3,2],[4,3]])
for r in range(1,22):
    x,y=x+2*y,x+y
    if r%2==0 or r==1:continue
    N=x*y;c=x*x+2*y*y
    assert gcd(x,y)==1 and x%2==y%2==1 and x*x-2*y*y==-1 and y<x<2*y
    assert C**r==s.Matrix([[c,2*N],[4*N,c]])
    assert c%x==1 and c%y==y-1
    V,W=(x+y)//2,(x-y)//2
    assert V+c*W==N*(2*y-x) and abs(V)+abs(W)==x
    for p,q in product(range(-5,6),repeat=2):
        if (p-q)%2:continue
        V=(x*p+y*q)//2; W=(x*p-y*q)//2
        assert (V+c*W)%N==0
        assert abs(V)+abs(W)==max(x*abs(p),y*abs(q))
        if V or W: assert abs(V)+abs(W)>=x
    if r<=5:
        for V,W in product(range(-x,x+1),repeat=2):
            assert int((V+c*W)%N==0)==int((V+W)%x==0 and (V-W)%y==0)
            if (V or W)and(V+c*W)%N==0:assert abs(V)+abs(W)>=x
# Negative trace approximant uses adjoint, not inverse (nonunitary scalar exact example).
for n in range(1,12):
    eps=F(1,100); U=F(1);V=1-eps
    assert abs(U**n-V**n)<=n*eps*(1+eps)**(n-1)
    assert V**n!=1/V**n
# Chebyshev/Taylor coefficient budgets via polynomial recurrence exact parity and Fourier relation.
u=s.symbols('u');z=s.symbols('z')
for n in range(1,16):
    assert s.expand(s.chebyshevt(n,(z+1/z)/2) -(z**n+z**(-n))/2)==0
print("TRACE107 exact Pell alias, adjoint powers and Chebyshev basis PASS",flush=True)
# 108/109 exact four-sheet Gauss identity mod 8 and deck laws.
zz=s.symbols('z')
phi8=zz**4+1
for N in (1,3,5,7,9,11,17,31):
    for d in range(8):
        left=sum(zz**((2*d*m-3*N*m*m)%8)for m in range(4))
        right=2*zz**((-3*N+3*N*d*d)%8)
        assert s.rem(left-right,phi8)==0
    for x,y in product(range(N),repeat=2):
        assert (3*x*x-2*x*y+3*y*y-3*(x-3*y)**2)%8==0
Q,t=s.symbols('Q t')
F0=lambda Q,t:-(3*Q*Q-2*Q*t+3*t*t)/8
assert s.expand(F0(Q,t+4)-F0(Q,t)-Q+3*t+6)==0
assert s.expand(F0(Q+1,t)-F0(Q,t-3)+2*t-3)==0
# independent graded recursion in Laurent z with lambda=i*kappa set kappa=1.
def add(A,B):
    C=defaultdict(lambda:s.S(0),A)
    for k,v in B.items():C[k]+=v
    return {k:s.expand(v)for k,v in C.items()if s.expand(v)!=0}
def scale(A,c):return {k:s.expand(v*c)for k,v in A.items()}
def mul(A,B):
    C=defaultdict(lambda:s.S(0))
    for k,v in A.items():
      for j,w in B.items():C[k+j]+=v*w
    return {k:s.expand(v)for k,v in C.items()if s.expand(v)!=0}
R={0:s.S(1),1:-s.Rational(1,2),-1:-s.Rational(1,2),7:s.Rational(1,2),-7:s.Rational(1,2),6:-s.Rational(1,4),-6:-s.Rational(1,4),8:-s.Rational(1,4),-8:-s.Rational(1,4)}
us=scale(R,(-3-4*I)/1000)
D=lambda n,A:{k:s.expand(I*(s.Integer(k)-s.Rational(3*n,4))*v)for k,v in A.items()}
g2=scale(mul(us,D(1,us)),I/2)
g3=scale(mul(us,add(scale(D(2,g2),I),scale(mul(D(1,us),D(1,us)),-s.Rational(1,2)))),s.Rational(1,3))
g4=scale(mul(us,add(add(scale(D(3,g3),I),scale(mul(D(1,us),D(2,g2)),-1)),scale(mul(mul(D(1,us),D(1,us)),D(1,us)),-I/6))),s.Rational(1,4))
u4=mul(mul(us,us),mul(us,us))
closed=scale(D(4,D(4,D(4,u4))),-I/96)
assert add(g4,scale(closed,-1))=={}
assert mul(mul(R,R),mul(R,R))[2]==s.Rational(245,32)
assert g4[2]==-s.Rational(25823,614400000000000)-I*s.Rational(343,12800000000000)
assert -8*s.re(g4[2])*16==s.Rational(25823,4800000000000)
assert F(25823*81,4800000000000)>F(4,10**7)
# Protected point Hessian exact symbolic Fourier derivatives of actual symbol.
q,p=s.symbols('q p',real=True)
rr=lambda q:(1-s.cos(14*s.pi*q))*(1+s.cos(2*s.pi*q))
g=s.cos(14*s.pi*q)+rr(q)/10+rr(q)*s.sin(2*s.pi*q)/100-s.Rational(1,10)+rr(q+s.Rational(1,2))*(-3*s.cos(2*s.pi*p)+4*s.sin(2*s.pi*p))/500
for j,(Q,P) in enumerate([(0,0),(0,s.Rational(1,2)),(s.Rational(1,2),0),(s.Rational(1,2),s.Rational(1,2))]):
    subs={q:Q,p:P};val=s.simplify(g.subs(subs))
    assert val==(s.Rational(9,10) if j<2 else -s.Rational(11,10))
    assert all(s.simplify(s.diff(g,var).subs(subs))==0 for var in (q,p))
    assert s.simplify(s.diff(g,p,2).subs(subs))==s.simplify(s.diff(g,q,p).subs(subs))==0
    hqq=s.simplify(s.diff(g,q,2).subs(subs)*125/s.pi**2)
    assert hqq==[-19606,-19594,24306,24894][j]
# Critical phases, stationary equations, sheets at t=0.
rows=[(0,0,0,0,0),(0,2,-1,F(1,2),F(1,2)),(F(1,2),1,-1,0,F(3,4)),(F(1,2),3,-2,F(1,2),F(3,4))]
for q0,m,n,p0,f in rows:
    Q=s.Rational(q0);ss=Q+m
    assert ((-3*Q+ss)/4)%1==p0
    assert (F0(Q,ss)-n*Q)%1==f
# Exact protected line permutation under L, all 16 points.
pts={(F(q,2),F(j,8)) for q in range(2) for j in range(8)}
def Lmap(x):
    q,p=x;return ((3*q-4*p)%1,(-2*q+3*p)%1)
assert all(Lmap(x) in pts and Lmap(Lmap(x))==x for x in pts)
assert sum(Lmap(x)==x for x in pts)==4
# L Hessian trace correction and lower constant arithmetic.
v=s.symbols('v')
for coeff,aqq in zip((39212,39188,-48612,-49788),(-19606,-19594,24306,24894)):
    L=s.Matrix([[3,-4],[-2,3]])
    # t_* a_qq = v*aqq/2
    D=s.Matrix([[1,0],[v*aqq/2,1]])*L
    assert s.trace(D)==6+coeff*v
assert F(11,10)*6150-F(9,10)*F(3,2)==F(135273,20)
print("TRACE108/109 four-sheet Gauss/deck, full graded quartic and protected Hessian PASS",flush=True)
# TRACE109 projection and commutant with repeated eigenvalues, ratio degeneracy.
U=s.diag(1,1,-1,I)
A=s.Matrix([[1,2+I,3,0],[2-I,-1,1,I],[3,1,2,4],[0,-I,4,-2]])
Qm=s.Matrix(4,4,lambda i,j:A[i,j]if U[i,i]==U[j,j]else 0)
assert s.trace(Qm*U)==s.trace(A*U) and s.trace(Qm)==s.trace(A)
B=s.Matrix(4,4,lambda i,j:A[i,j]/(1-U[i,i]*s.conjugate(U[j,j]))if U[i,i]!=U[j,j]else 0)
assert (A-Qm-(B-U*B*U.H)).applyfunc(s.simplify)==s.zeros(4)
def ad(A):return s.kronecker_product(A,s.eye(4))-s.kronecker_product(s.eye(4),A.T)
T=s.kronecker_product(U,U.conjugate()); ratios=list(T.diagonal())
Ap=ad(A); Q2=s.Matrix(16,16,lambda i,j:Ap[i,j]if ratios[i]==ratios[j]else 0)
assert Q2==ad(Qm)
assert s.simplify(s.trace(Q2.H*Q2)-8*s.trace(Qm.H*Qm)+2*s.trace(Qm)**2)==0
print("TRACE109 exact multiplicity/ratio-degenerate projection PASS",flush=True)
# TRACE110 Pell scalar-root arithmetic and 7-adic tower.
def algmul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def algpow(a,n):
    v=(1,0)
    while n:
        if n%2:v=algmul(v,a)
        a=algmul(a,a);n//=2
    return v
for k in range(6):
    r=3*7**k; a,b=algpow((3,2),r)
    N=b//2; assert b%2==0 and N%2==1
    val=0
    while N%7==0:val+=1; N//=7
    assert val==k+1
# Exact kernel size via Smith normal form bound for small moduli; use det divisor argument.
from sympy.matrices.normalforms import smith_normal_form
S=s.Matrix([[3,4],[2,3]])
for m in range(1,13):
    D=S**m-s.eye(2); smith=smith_normal_form(D,domain=s.ZZ)
    for N in (3,5,7,9,15,21):
        count=sum(int(all((D*s.Matrix([a,b]))[j]%N==0 for j in (0,1)))for a,b in product(range(N),repeat=2))
        assert count==gcd(N,abs(int(smith[0,0])))*gcd(N,abs(int(smith[1,1])))<=abs(int(D.det()))
# Fejer square Fourier integral normalization exactly.
for Hn in range(2,100):
    weights=[F(Hn-abs(j),Hn)for j in range(1-Hn,Hn)]
    assert sum(x*x for x in weights)==F(2*Hn*Hn+1,3*Hn)
print("TRACE110 exact Pell tower and bare kernel determinant bounds PASS",flush=True)
