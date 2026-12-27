#!/usr/bin/env python3
"""Exact finite rational and symbolic constituent controls; no actual-map limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial, prod
from collections import defaultdict
import sympy as s

# TRACE028: right cyclic Hessian, including r=1,2 aliases.
def add(a,b): return a+b
def h(a,b): return (-3*a*a.T+a*b.T+b*a.T-3*b*b.T)/4
A,B=3,4
for r in range(1,21):
    e=[s.eye(r+2)[:,i] for i in range(r+2)]
    c,d=e[r:]
    x=e[0]
    z=[x+d]+e[1:r]+[x+c]
    H=h(x+c,x)-h(x+d,x)+sum((h(z[j],z[j+1]) for j in range(r)),s.zeros(r+2))
    base=s.Matrix(r,r,lambda i,j:-s.Rational(3,2)*int(i==j)+s.Rational(1,4)*(int(j==(i+1)%r)+int(j==(i-1)%r)))
    assert H[:r,:r]==base
    v=-e[0] if r==1 else (-5*e[0]+e[r-1])/4
    w=s.zeros(r+2,1) if r==1 else (-e[0]+e[1])/4
    assert H[:r,r]==v[:r,:] and H[:r,r+1]==w[:r,:]
    assert H[r,r+1]-(H[r,:r]*base.inv()*H[:r,r+1])[0]==s.Rational(A+1,4*B)
    assert A*A-B*B//2==1
    A,B=3*A+2*B,4*A+3*B

# Noncommuting rational unitary fixtures (real orthogonal suffices for this control).
def house(v):
    v=s.Matrix(v)
    return s.eye(len(v))-2*v*v.T/(v.T*v)[0]
U=house([1,2,3])*house([2,-1,1])
assert U*U.T==s.eye(3) and U!=U.T
N=U.rows
def slice(U,c): return s.Matrix(N,N,lambda i,j:U[i,j] if (i-j)%N==c else 0)
def frame(U):return [slice(U,c).T for c in range(N)]
C=frame(U)
CT=frame(U.T)
for r in range(0,9):
    for c,d in product(range(N),repeat=2):
        assert s.trace(C[c].T*C[d]*U**r)==s.trace(CT[-c%N].T*(U.T)**r*CT[-d%N])
# Composition counts and first-pinch exact scalar weights, no asymptotic claims.
for m0 in range(1,11):
    for m1 in range(m0,13):
        for j in range(1,m0+1):
            q=F(1) if j==1 else sum(F(comb(t+j-2,j-2),comb(max(m0,t+j)-1,j-1)) for t in range(m1-j+1))
            assert q==1+(j-1)*sum((F(1,m-1) for m in range(m0+1,m1+1)),F(0))
        for z in [F(0),F(1,5),F(3,4),F(1)]:
            d=1-z; spans=[(max(0,m0-1-p),m1-1-p) for p in range(m1)]
            assert d*sum(sum(z**n for n in range(a,b+1)) for a,b in spans)==sum(1-z**m for m in range(m0,m1+1))
            assert sum(z**a for a,b in spans)==m1-m0+1+sum(z**k for k in range(1,m0))
            if z:
                assert d*sum(z**(-p-1)*(b-a+1) for p,(a,b) in enumerate(spans))==sum(z**(-m)-1 for m in range(m0,m1+1))
                assert d*sum(z**(-p-1) for p in range(m1))==z**(-m1)-1

# TRACE053: exact same-phase path channel, pairings, collision multiplicity,
# and degree-2 entry formula for nonsymmetric orthogonal fixture.
for n in range(1,6):
    paths=list(product(range(N),repeat=n))
    def occ(a):return tuple(sorted(a))
    amp={a:prod(U[a[k+1],a[k]] for k in range(n-1)) for a in paths}
    # Matrix acting on Z=SXS*, rows (out a_n,b_n), columns (in a_1,b_1).
    true=s.zeros(N*N); groups=defaultdict(list)
    for a in paths:groups[occ(a)].append(a)
    for group in groups.values():
        for a,b in product(group,repeat=2):
            true[a[-1]*N+b[-1],a[0]*N+b[0]]+=amp[a]*amp[b]
    # Recover exact true map by every permutation weighted 1/stabilizer size.
    recovered=s.zeros(N*N); ident=s.zeros(N*N)
    for a in paths:
        stab=prod(factorial(a.count(i)) for i in range(N))
        for sig in permutations(range(n)):
            b=tuple(a[k] for k in sig)
            recovered[a[-1]*N+b[-1],a[0]*N+b[0]]+=s.Rational(1,stab)*amp[a]*amp[b]
        ident[a[-1]*(N+1),a[0]*(N+1)]+=amp[a]**2
    assert true==recovered
    P=U.applyfunc(lambda x:x*x)
    for i,j in product(range(N),repeat=2):
        assert ident[i*(N+1),j*(N+1)]==(P**(n-1))[i,j]
    if n==2:
        error=s.zeros(N*N)
        for i,j in product(range(N),repeat=2):
            if i!=j:error[i*N+j,j*N+i]=U[i,j]*U[j,i]
        assert true-ident==error

# Fourier/symmetric-Hadamard counting (all phases equal for permutations).
for m in range(3,81):
    assert F(4*comb(m,2)+m,m*m)==2-F(1,m)
    assert F(36*comb(m,3)+9*m*(m-1)+m,m**3)==6-F(9,m)+F(4,m*m)

# TRACE054: exact matrix increment and commutator signs, singular weighted
# Cauchy for arbitrary rational Hermitian matrices (complex entries included).
I=s.I
P=s.diag(1,0,1)
A=house([2,1,-2])*s.diag(2,3,5)*house([2,1,-2])
C=s.Matrix([[1,2+I,3-I],[2-I,-2,4+2*I],[3+I,4-2*I,1]])
for p,q in product([s.Rational(1,3),s.Rational(3,2),4],[-2,0,s.Rational(5,7)]):
    T=A+p*P
    D=C+I*p*(A*P-P*A)+q*P
    X=C+I*p*A*P
    Y=q*P-I*p*P*A
    assert X+Y==D and P*Y==Y
    xnorm=s.expand(s.trace(X.H*A.inv()*X))
    ynorm=s.expand(s.trace(Y.H*Y)/p)
    assert s.expand(xnorm-s.trace(C*A.inv()*C)-p*p*s.trace(P*A))==0
    assert s.expand(ynorm-q*q*s.trace(P)/p-p*s.trace(P*A*A))==0
    assert s.expand(xnorm+ynorm-s.trace(D*T.inv()*D))>=0
    assert s.trace(T**3-A**3)==3*p*s.trace(P*A*A)+3*p*p*s.trace(P*A)+p**3*s.trace(P)
    J=T*T-T-I*D
    assert s.expand(s.trace(J.H*J*T.inv())-s.trace(T**3-2*T*T+T)-s.trace(D*T.inv()*D))==0
# Pointwise Poisson correction is a polynomial identity.
p,a=s.symbols('p a')
energy=-p**3+2*a*p*p-p
p2=-2*p**3+3*a*p*p-p
assert s.expand(3*energy-(p**3-p)-2*p2)==0
print("PASS right Hessian r=1..20; transpose compressed entries r=0..8; composition weights and deconvolution; exact phase channel same-phase n=1..5; symmetric Hadamard defects m=3..80; noncommuting jet matrices and Poisson identity")
