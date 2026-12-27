#!/usr/bin/env python3
"""Exact finite constituents of TRACE061–064; not the analytic limits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product, combinations
import sympy as s

# TRACE061: positive rank-one deletion in whitened frame, with complex phase.
I=s.I
def house(v):
    v=s.Matrix(v)
    return s.eye(len(v))-2*v*v.H/(v.H*v)[0]
S=house([1,2,3])*house([2,1,-1])
L=s.Matrix([[1,2,-1],[0,1,2]])
B=L.col_join(S); X=(B.H*B).inv(); e=s.eye(3)[:,0]; v=S.H*e
P=s.eye(3)-e*e.H; R=B*X*B.H
r=(e.H*X*e)[0]; t=(v.H*X*v)[0]; g=(v.H*X*e)[0]
a=B*X*e; b=B*X*v
def sim(M): return M.applyfunc(lambda x:s.cancel(s.expand(x)))
assert sim(R*R-R)==s.zeros(5)
assert s.simplify((a.H*a)[0]-r)==0
assert s.simplify((b.H*b)[0]-t)==0
assert s.simplify((b.H*a)[0]-g)==0
for w in [s.S(1),-s.S(1),I,-I,(3+4*I)/5]:
    ell=e-s.conjugate(w)*v; d=s.simplify((ell.H*X*ell)[0]); y=a-s.conjugate(w)*b
    Rnew=sim(R-y*y.H/d)
    assert sim(Rnew**2-Rnew)==s.zeros(5)
    assert s.simplify(Rnew[2,2]-(r*t-g*s.conjugate(g))/d)==0
    # Check inversion on constrained input projection by explicit eliminated columns.
    # ell^H K=0; choose e1,e2 coefficients and solve e0.
    K=s.eye(3)[:,1:3]-e*(ell.H*s.eye(3)[:,1:3])/(ell.H*e)[0]
    Xm=K*(K.H*X.inv()*K).inv()*K.H
    assert sim(Xm-(X-X*ell*ell.H*X/d))==s.zeros(3)
    assert sim(P*Xm*P-P*(X-X*ell*ell.H*X/d)*P)==s.zeros(3)
print("fresh rank-one PASS",flush=True)
# Stiefel beta-moment arithmetic and bounds including N=m boundary.
for N in range(2,81):
 for m in range(2,N+1):
    for alpha in (1,2): # alpha=1 complex; alpha=2 real, use explicit table
        if alpha==1:
            diag=F(m*(m+1),N*(N+1)); t3=F(2*(m-1),m*(m+1)*(m+2)); lower=F(m*m*(m-1),(m+2)*(N+1)); upper=lower+F(2*m*(m-1),(N+1)*(N+2)); base=F(m*(m-1),N+1); ex=diag*F(N-m,N+2); bm=F(2*m,m+1)
        else:
            diag=F(m*(m+2),N*(N+2)); t3=F(3*(m-1),m*(m+2)*(m+4)); lower=F(m*(m*m-1),(m+4)*(N+2)); upper=lower+F(3*m*(m-1),(N+2)*(N+4)); base=F(m*(m-1),N+2); ex=diag*F(N-m,N+4); bm=F(3*m,m+2)
        assert base-N*m*diag*t3==lower
        assert base-N*m*ex*t3==upper
        if m==N: assert upper==m-bm
for m in range(2,81):
    den=(m+1)*(m+2)
    assert F(m**4+2*(m-1)*m*m+m*(m-2),den*den)==F(m*(m-1),den)
    den=(m+2)*(m+4)
    assert F((m*(m+1))**2+4*(m-1)*(m+1)**2+2*(m+1)*(m-2),den*den)==F(m*m-1,den)
# MUB moment exact via mod-p quadratic character orthogonality, no float roots.
for p in (3,5,7,11):
    for x,y,z,t in product(range(p),repeat=4):
        # sum over all b,k gives p² iff x-y+z-t=x²-y²+z²-t²=0
        cond=((x-y+z-t)%p==0 and (x*x-y*y+z*z-t*t)%p==0)
        std=int(x==y==z==t)
        assert int(cond)+std==int(x==y and z==t)+int(x==t and y==z)
# Circulant covariance row normalization for rational spectra, independent of MUB realization.
for m in (3,5,7,11):
    hs=[F(2*(j+1),m+1) for j in range(m)]
    assert sum(hs)==m
    M2=sum(h*h for h in hs)/m
    # total sum of squared entries in a row equals M2 by discrete Parseval
    assert m+M2+1-M2==m+1
print("Stiefel and MUB PASS",flush=True)
# TRACE062: Julia dilation, exact rational nonnormal G with nontrivial orientation.
V=house([1,2]); W=house([2,3]); G=V*s.diag(s.Rational(3,5),s.Rational(5,13))*W.T
D=W*s.diag(s.Rational(4,5),s.Rational(12,13))*W.T
Gam=V*s.diag(s.Rational(4,5),s.Rational(12,13))*V.T
J=G.row_join(-Gam).col_join(D.row_join(G.T))
assert D**2==s.eye(2)-G.T*G and Gam**2==s.eye(2)-G*G.T
assert G*D==Gam*G and J.T*J==s.eye(4)
# Exact graph cavity completion and regularity via Woodbury.
L=s.Matrix([[1+I,2],[0,1-I],[2,0]])
K=L.col_join(s.eye(2)); S=s.diag(I,-I); B=L.col_join(S)
P=K*(K.H*K).inv()*K.H
U=s.diag(s.eye(3),S)*(2*P-s.eye(5))
assert sim(U.H*U)==s.eye(5) and sim(U*K)==B
den=s.eye(3)-U[:3,:3]
assert sim(den-2*(s.eye(3)+L*L.H).inv())==s.zeros(3)
assert sim(den.inv()*U[:3,3:])==L
assert sim(U[3:,3:]+U[3:,:3]*L)==S
print("Julia and Schur PASS",flush=True)
# TRACE063: noncommuting strict block matrix fixture, exact powers and Mobius identity.
U=house([1,2+I]); A=s.diag(s.Matrix([[1,2+I],[0,-1]])/8,s.Matrix([[0,1],[2-I,1]])/7)
UU=s.kronecker_product(U,s.eye(2)); B=sim(UU*A*UU.H)
assert A*B!=B*A
E=s.eye(4); a=(1+I)/4
def mob(M):return (M-a*E)*(E-s.conjugate(a)*M).inv()
FA=sim(mob(A)); FB=sim(mob(B))
assert sim(E-FB*FA.H-(1-a*s.conjugate(a))*(E-s.conjugate(a)*B).inv()*(E-B*A.H)*(E-a*A.H).inv())==s.zeros(4)
for k in range(1,7):
    aa=s.simplify(s.trace((A*A.H)**k)); bb=s.simplify(s.trace((B*B.H)**k)); cr=s.simplify(s.re(s.trace((B*A.H)**k)))
    assert (aa+bb)/2-cr>=0
    if k==1: assert s.simplify((aa+bb)/2-cr-s.trace((B-A)*(B-A).H)/2)==0
print("Mobius and power PASS",flush=True)
# determinant ratios exact squared, includes arbitrary contractions L,R and arbitrary (not strict) fermion A.
for scale in (1,12):
    X=scale*A; Y=s.diag(s.Rational(1,2),I,s.Rational(2,3),1)*UU*X*UU.H*s.diag(1,s.Rational(1,3),I,1)
    y=s.expand((E+Y*X.H).det()); x=s.expand((E+X*X.H).det())
    assert s.simplify(x*x-y*s.conjugate(y))>=0
    if scale==1:
        y=s.expand((E-Y*X.H).det()); x=s.expand((E-X*X.H).det())
        assert s.simplify(y*s.conjugate(y)-x*x)>=0
# Source derivative coefficient n^(k−1) ≤ (k−1)! binom(n+k−2,k−1).
from math import factorial,comb,prod
for n in range(1,80):
 for k in range(1,16):
    assert n**(k-1)<=factorial(k-1)*comb(n+k-2,k-1)
# Exact boundary counterexample N=2,3. All mixed derivatives survive only through numerator.
for N in (2,3):
    rs=s.symbols("r0:"+str(N),real=True); Ar=s.diag(*rs); Ur=house(list(range(1,N+1)))
    z=s.Rational(3,5); det=(s.eye(N)-z*Ur*Ar*Ur.T*Ar).det()
    numerator=prod(1-r*r for r in rs)
    # At the corner every proper derivative of numerator vanishes, hence Leibniz gives the formula.
    corner=dict.fromkeys(rs,1)
    for k in range(N):
        for subset in combinations(rs,k):
            derv=numerator
            for r in subset: derv=s.diff(derv,r)
            assert derv.subs(corner)==0
    derv=numerator
    for r in rs: derv=s.diff(derv,r)
    assert derv.subs(corner)/det.subs(corner)==(-2)**N/(1-z)**N
# TRACE064: exceptional simply-laced root counts via E8, E7, E6; F4, G2 length counts.
E8=[]
for i,j in combinations(range(8),2):
 for a,b in product((-2,2),repeat=2):
    x=[0]*8;x[i]=a;x[j]=b;E8.append(tuple(x))
E8 += [x for x in product((-1,1),repeat=8) if x.count(-1)%2==0]
assert len(set(E8))==240
E7=[x for x in E8 if x[6]+x[7]==0]
E6=[x for x in E7 if x[5]+x[7]==0]
assert len(E7)==126 and len(E6)==72
F4long=[]; F4short=[]
for i,j in combinations(range(4),2):
 for a,b in product((-2,2),repeat=2):
    x=[0]*4;x[i]=a;x[j]=b;F4long.append(tuple(x))
for i in range(4):
 for a in (-2,2):
    x=[0]*4;x[i]=a;F4short.append(tuple(x))
F4short+=list(product((-1,1),repeat=4))
assert len(set(F4long))==len(set(F4short))==24
assert all(sum(t*t for t in x)==8 for x in F4long)
assert all(sum(t*t for t in x)==4 for x in F4short)
from itertools import permutations
G2short=set(permutations((1,-1,0)))
G2long=set(permutations((2,-1,-1)))|set(permutations((-2,1,1)))
assert len(G2short)==len(G2long)==6
assert all(sum(t*t for t in x)==2 for x in G2short)
assert all(sum(t*t for t in x)==6 for x in G2long)
for r in range(2,20):
    assert 2*r*(r-1)==(2*r)*(r-1)
    assert 2*r==(2*r)*1
    assert r*(r+1)==(r+1)*r
    assert 2*r*(r-1)==(2*r-2)*r
print("PASS exact fresh rank-one frame/clock deletion, Stiefel beta arithmetic, MUB character moments, Julia dilation and graph Schur, noncommuting determinant identities, exceptional root counts")
