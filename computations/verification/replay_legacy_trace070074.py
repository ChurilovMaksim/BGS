#!/usr/bin/env python3
"""Exact finite constituents of TRACE070–074; no actual-map convergence."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product
from math import factorial,ceil
import sympy as s

# TRACE070: direct finite weighted-shift trace words; no logarithm approximation.
def walk(N,ss):
    out=F(0)
    lo,hi=-2*N+1,2*N-1
    for k0 in range(lo,hi+1,2):
        k=k0; a=F(1)
        for step in ss:
            q=k-2*step
            if not lo<=q<=hi: a=0;break
            a*=F(k-step,k); k=q
        if k==k0:out+=a
    return out
for N in range(1,25):
    H1=[sum((F(2,2*j+1) for j in range(k)),F(0)) for k in range(N+1)]
    H2=[sum((F(4,(2*j+1)**2) for j in range(k)),F(0)) for k in range(N+1)]
    for n in range(1,2*N+4):
        t1=walk(N,[n,-n]); t2=walk(N,[2*n,-2*n]);t3=walk(N,[n,n,-2*n])
        t4b=walk(N,[n,n,-n,-n]);t4a=walk(N,[n,-n,n,-n])
        m2=N-t1/2
        assert m2==(F(n,2)+F(n,4)*(H1[N]-H1[abs(N-n)]) if n<=2*N else N)
        kappa=-N+2*t1-t2/2+2*t3-2*t4b-t4a
        if n<N:
            target=F(n,8)*(2*H1[N-n]-H1[N]-H1[abs(N-2*n)])-F(n*n,8)*(H2[N]-H2[N-n])
        elif n<=2*N:
            target=N-n-F(n,4)*(H1[N]-H1[n-N])-F(n*n,8)*(H2[N]-H2[n-N])
        else:target=-N
        assert kappa==target
        assert kappa<=F(N,8)*H1[N]
        assert m2*m2+kappa>=0
        if n>=2*N-1: assert kappa==-N
        k2=-N+2*max(N-n,0)-max(N-2*n,0)
        var=min(n,N)**2+k2
        assert var<=N*N-N
    for a,b in product(range(1,10),range(1,11)):
        tau=F(a,b); d=abs(N-ceil(N*tau))
        assert d+1>=N*abs(tau-1)
print("CUE/CSE exact shift moments and ceil step PASS",flush=True)

# TRACE071: alternating short gaps, positive exact overlap with top-hat h.
# h=1/2 on interval w=3/4 (discontinuous finite auxiliary probe), a=1/2.
# Formula compares common-origin product integrals, computed by partitioning origin.
def laplace_integral(points,m,w):
    cuts={F(0),F(m)}
    for x in points:
        cuts.update((x%m,(x-w)%m))
    cuts=sorted(cuts)
    total=F(0)
    for l,r in zip(cuts,cuts[1:]):
        t=(l+r)/2
        count=sum(0<=(x-t)%m<w for x in points)
        total+=(r-l)*F(1,2)**count
    return total/m
for m in range(2,26,2):
    U=list(map(F,range(m))); V=[F(j)-F(j%2,2) for j in range(m)]
    assert laplace_integral(V,m,F(3,4))-laplace_integral(U,m,F(3,4))==F(1,32)
# TRACE072: Sylvester Walsh tensor B^2=I, trace zero, exact correlations from roots of unity.
for d in range(1,7):
    N=2**d
    H=s.Matrix(N,N,lambda i,j:(-1)**((int(i)&int(j)).bit_count()%2))
    assert H*H==N*s.eye(N) and s.trace(H)==0
    for T in range(1,N+1):
        assert F(sum(int((j-k)%N==0) for j,k in product(range(T),repeat=2)),T*T)==F(1,T)
print("Alternating-gap and clock Walsh witnesses PASS",flush=True)

# TRACE073: exact feedback/transient lift and conditional moments.
def house(v):
    v=s.Matrix(v);return s.eye(len(v))-2*v*v.H/(v.H*v)[0]
def simp(M):return M.applyfunc(lambda x:s.cancel(s.expand(x)))
def norm2(v):return s.expand((v.H*v)[0])
N=4
P=s.Matrix([[1,2,3,4],[2,3,4,1],[3,4,1,2],[4,1,2,3]])/10
J=s.ones(N)/N
assert P*s.ones(N,1)==s.ones(N,1) and s.ones(1,N)*P==s.ones(1,N)
Pc=P[:2,:2]+P[:2,2:]*(s.eye(2)-P[2:,2:]).inv()*P[2:,:2]
assert Pc*s.ones(2,1)==s.ones(2,1) and s.ones(1,2)*Pc==s.ones(1,2)
for x in [s.Matrix([1,-1]),s.Matrix([2+s.I,-2-s.I])]:
    t=(s.eye(2)-P[2:,2:]).inv()*P[2:,:2]*x; z=x.col_join(t); z0=(s.eye(N)-J)*z
    for threshold in [0,s.Rational(1,4),s.Rational(3,4),1]:
        assert s.expand(norm2((P-J)*z0)-threshold**2*norm2(z0)-norm2(Pc*x)+threshold**2*norm2(x)-(1-threshold**2)*(norm2(t)-s.Abs(sum(t))**2/N))==0
C=house([1,2,3,4])*s.diag(s.Rational(1,2),s.I/3,s.Rational(3,4),s.Rational(2,3))*house([2,-1,1,3])
Cc=C[:2,:2]+C[:2,2:]*(s.eye(2)-C[2:,2:]).inv()*C[2:,:2]
for x in [s.Matrix([1,-1]),s.Matrix([2+s.I,-2-s.I])]:
    t=(s.eye(2)-C[2:,2:]).inv()*C[2:,:2]*x; z=x.col_join(t)
    for threshold in [0,s.Rational(1,4),s.Rational(3,4),1]:
        assert s.expand(norm2(C*z)-threshold**2*norm2(z)-norm2(Cc*x)+threshold**2*norm2(x)-(1-threshold**2)*norm2(t))==0
# Compare positive inertia at rational singular thresholds by exact leading-minor LDL signs.
def inertia_positive(H):
    ds=[s.S(1)]+[s.simplify(H[:j,:j].det()) for j in range(1,H.rows+1)]
    if any(d==0 for d in ds):return None
    return sum(int(bool(ds[j]/ds[j-1]>0)) for j in range(1,len(ds)))
for big,small in [(P-J,Pc-s.ones(2)/2),(C,Cc)]:
    tested=0
    for k in range(1,32):
        threshold=s.Rational(k,32)
        ib=inertia_positive(simp(big.H*big-threshold**2*s.eye(big.rows)))
        ia=inertia_positive(simp(small.H*small-threshold**2*s.eye(small.rows)))
        if ib is not None and ia is not None:
            tested+=1; assert ia<=ib
    assert tested>=25
# Exact Walsh feedback counterexample: eliminate first at phase=1.
S=s.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
A=S[1:,1:]; c=S[1:,:1]; b=S[:1,1:]; a=S[0,0]; d=1-a*a
S1=A+c*b/(1-a)
assert S1*S1.T==s.eye(3)
assert S1.applyfunc(lambda x:x*x)==s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
assert A.applyfunc(lambda x:x*x)+c.applyfunc(lambda x:x*x)*b.applyfunc(lambda x:x*x)/d==s.ones(3)/3
# General complex feedback decomposition for fixed phase and rational unitary.
S=house([1,2+s.I,3])*house([2,1,-1])
A=S[:2,:2]; c=S[:2,2:]; b=S[2:,:2]; a=S[2,2]
mag=lambda M:M.applyfunc(lambda x:s.expand(x*s.conjugate(x)))
rev=lambda M:simp(M.multiply_elementwise(M.H))
d=s.simplify(1-a*s.conjugate(a))
C=s.diag(*c)*A.conjugate()*s.diag(*list(b))
C0=s.diag(*c)*A.H*s.diag(*list(b)); vv=c.multiply_elementwise(b.H)
for w in [1,-1,s.I,-s.I,(3+4*s.I)/5]:
    q=s.cancel(w/(1-a*w)); z=s.cancel(q*s.conjugate(q)-1/d)
    S1=simp(A+c*q*b)
    assert simp(S1*S1.H)==s.eye(2)
    assert simp(mag(S1)-mag(A)-mag(c)*mag(b)/d-q*C-s.conjugate(q)*C.conjugate()-z*mag(c)*mag(b))==s.zeros(2)
    assert simp(rev(S1)-rev(A)-q*C0-s.conjugate(q)*C0.H-(q*s.conjugate(q))*vv*vv.H)==s.zeros(2)
print("Censor lifts, Walsh counterexample and feedback decompositions PASS",flush=True)

# TRACE074: genuinely complex rank-one correction and the forced peak.
def hh(c,d):
    v=c-d
    if v==s.zeros(c.rows,1):return s.eye(c.rows)
    return simp(s.eye(c.rows)-v*v.H/(1-(d.H*c)[0]))
for n in (4,5,6):
    i,j=0,1; a=s.zeros(n,1); a[2]=s.Rational(3,5); a[3]=s.Rational(4,5)
    beta=a
    Z=house([k+1+s.I*(k%2) for k in range(n)])*house(list(range(n,0,-1)))
    L=hh(Z[:,j],beta); W=simp(L*Z); r=W.H[:,i]; R=hh(a,r); S=simp(W*R)
    assert simp(L.H*L)==s.eye(n) and simp(R.H*R)==s.eye(n)
    assert simp(S.H*S)==s.eye(n)
    assert S[:,j]==beta and simp(S*a)==s.eye(n)[:,i] and S[i,:]==a.H
    P=mag(S)
    assert s.expand((P*P)[i,j])==s.Rational(337,625)
    assert (S-Z).rank()<=2
# Exact Haar Dirichlet and sphere moment simplification.
for n in range(2,101):
    d4=F(factorial(n-1),factorial(n+3))
    Es22=n*24*d4+n*(n-1)*4*d4
    Es2=F(2,n+1);Es3=F(6,(n+1)*(n+2))
    assert Es22==F(4*(n+5),(n+1)*(n+2)*(n+3))
    val=n*Es22+(1-Es2-2*Es3+2*Es22)-1
    assert val==F(2*(n-1)*(n+4),(n+1)*(n+2)*(n+3))<=F(2,n)
print("Rank-one peak and Haar moment PASS",flush=True)
