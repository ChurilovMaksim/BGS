#!/usr/bin/env python3
"""Exact rational-complex finite adjoint/Poisson identity for RES-006.

Not a test of the limiting CUE law or of the seven-cut phase coupling.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sympy as sp
from itertools import product

I = sp.I
Q = sp.Rational

def clean(M):
    return M.applyfunc(sp.expand)

def eq(A,B):
    return clean(A-B) == sp.zeros(*A.shape)

def cases():
    # Repeated eigenvalues, exact clock-like phases, and nontrivial
    # exact orthogonal conjugations with rational real/imaginary entries.
    phase = [1,-1,I,-I,Q(3,5)+I*Q(4,5),Q(5,13)-I*Q(12,13)]
    yield sp.eye(2), [1,1]
    for n,idx in [(2,[0,4]),(3,[1,2,5]),(3,[4,4,5])]:
        R=sp.eye(n)
        for a,b,c,s in [(0,1,Q(3,5),Q(4,5))]+([(1,2,Q(5,13),Q(12,13))] if n==3 else []):
            G=sp.eye(n);G[a,a]=G[b,b]=c;G[a,b]=s;G[b,a]=-s
            R=G*R
        z=[sp.sympify(phase[i]) for i in idx]
        yield clean(R*sp.diag(*z)*R.T),z

def main():
    checks=0
    for U,z in cases():
        n=U.rows
        assert eq(U*U.H,sp.eye(n))
        A=sp.kronecker_product(U.conjugate(),U)
        J=sp.eye(n*n)
        assert eq(A*A.H,J)
        D=clean(Q(n*n,4)*(2*J-A-A.H))
        for q in (Q(1,7),Q(2,5),Q(9,10)):
            F=J-q*A; G=J-q*A.H
            P=clean(F.inv()+G.inv()-J)
            assert eq(clean(F*G*P),(1-q*q)*J)
            h2=Q(n*n,4)*(1-q)**2/q
            assert eq(clean((D+h2*J)*P),Q(n*n,4)*(1-q*q)/q*J)
            poisson=sum((1-q*q)/(1-q*(a*sp.conjugate(b)+b*sp.conjugate(a))+q*q) for a,b in product(z,repeat=2))/n**2
            assert sp.simplify(sp.expand(sp.trace(P)/n**2-poisson)) == 0
            T=sp.trace((D+h2*J).inv())/n
            assert sp.simplify(sp.expand(poisson-Q(n,4)*(1-q*q)/q*T)) == 0
            checks+=1
    print(f"legacy-resolvent-exact: PASS ({checks} rational-complex matrix cases, no asymptotic claim)")

if __name__=="__main__":
    main()
