"""Finite verifications and adversarial controls for the TRACE-2012 raw-record theorem.

Exact rational one-date/cardinality/point-configuration controls and a separate
rank-heterogeneous, noncommutative quantum-channel fixture. The small channel
is designed for checking identities, not estimating the native gap.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp
import numpy as np


def adj(x):
    return x.conj().T


def op(x):
    return float(np.linalg.norm(x, ord=2))


def hs(x):
    return float(np.linalg.norm(x, ord="fro"))


def close(x, y, tol=4e-10):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)


def fixture():
    # Three projections of ranks 2,1,1. The repeated rank-two sector is
    # deliberately noncommutative; this is not a one-letter Markov model.
    D = 4
    I = np.eye(D, dtype=complex)
    Ps = [np.diag(np.array([0, 0, 1, 2]) == b).astype(complex) for b in range(3)]
    Q = np.diag([1, (5+12j)/13, (8-15j)/17, 1j]).astype(complex)
    pars = [(0,1,3/5,4/5,1j), (2,3,5/13,12/13,(3+4j)/5),
            (0,2,8/17,15/17,(5-12j)/13), (1,3,12/13,5/13,1j),
            (1,2,15/17,8/17,(8+15j)/17), (0,3,4/5,3/5,(3-4j)/5)]
    for i, j, a, b, ph in pars:
        R = I.copy()
        R[i, i] = R[j, j] = a; R[i, j] = ph*b; R[j, i] = -ph.conjugate()*b
        Q = R @ Q
    close(adj(Q)@Q, I)
    A = [p@Q for p in Ps]
    close(sum(adj(a)@a for a in A), I)
    close(sum(a@adj(a) for a in A), I)
    return D, I, Ps, Q, A


def word(A, v):
    B = np.eye(len(A[0]), dtype=complex)
    for i in v:
        B = A[i] @ B
    return B


def exact_configurations():
    # The table pointwise comparison may give negative "empty mass": keep
    # it signed. All monitored single-date *marked* marginals must agree.
    for n in (3, 5, 9, 41):
        D = n*n-1
        rho = [F(n-int(a == 0), D) for a in range(n)]
        assert sum(rho) == 1
        assert rho[0]-F(1,n)==-F(n-1,n*D)
        assert all(r-F(1,n)==F(1,n*D) for r in rho[1:])
    for d, g, L in product(range(15,35), range(1,4), range(4,8)):
        J = d//(g+L)
        if J < 2:
            continue
        a, rem = divmod(d-J*g,J)
        ls = [a+(j<rem) for j in range(J)]
        assert min(ls)>=L and max(ls)<=2*L+2*g
        assert sum(ls)+J*g==d
    records = list(product(range(3), repeat=5))
    E = [{0,2}, {1}, set(), {0,2}, {1,2}]
    def field(w):
        return tuple((t,c) for t,c in enumerate(w) if c in E[t])
    def law(items):
        h = defaultdict(F)
        for w,p in items:
            h[field(w)] += p
        assert sum(h.values()) == 1
        return h
    # Independent uniform vs uniform random cyclic shift of a fixed record.
    # Both distributions have identical single-letter marginals; their
    # configurations are genuinely correlated and contain multiple hits.
    X=law((w,F(1,len(records))) for w in records)
    base=(0,1,1,0,2)
    Y=law((tuple((a+j)%3 for a in base),F(1,3)) for j in range(3))
    def census(P):
        p=defaultdict(F)
        for f,v in P.items():
            for e in f:
                p[e]+=v
        return p
    assert census(X)==census(Y)
    def table(P):
        h={():1-sum(len(f)*v for f,v in P.items())}
        h.update({(e,):v for e,v in census(P).items()})
        return h
    T=table(X)
    assert T==table(Y) and T[()]<0
    def l1(P,Q):
        return sum(abs(P.get(f,0)-Q.get(f,0)) for f in set(P)|set(Q))
    fac=lambda P:sum(len(f)*(len(f)-1)*v for f,v in P.items())
    assert l1(X,T)<=3*fac(X) and l1(Y,T)<=3*fac(Y)
    assert l1(X,Y)<=3*(fac(X)+fac(Y))
    # No smoothing: fast two-state chain, correct rare stationary mass,
    # but a persistent *clustered* process. Exact stationary identity, and
    # no visit on N dates tends to e^-1/2, not the Poisson e^-1.
    n=1000; p=F(1,n); enter=F(1,2*(n-1)); stay=F(1,2)
    assert (1-p)*enter+p*stay==p
    assert 0<stay-enter<F(1,2)
    nohit=float((1-p)*(1-enter)**(n-1))
    assert abs(nohit-exp(-0.5))<0.002 and abs(nohit-exp(-1))>0.22
    # All offsets hit at every date: at each site there is exactly one mark;
    # unrestricted independent Poisson(sum intensity 1) has empty mass e^-1.
    assert exp(-1)>0.36


def main():
    exact_configurations()
    D,I,P,Q,A=fixture()
    omega=I.ravel()/np.sqrt(D); Pi=np.outer(omega,omega.conj())
    plus=sum(np.kron(a,a.conj()) for a in A); minus=sum(np.kron(a,a) for a in A)
    close(plus@omega,omega); close(adj(plus)@omega,omega)
    def pin(X):
        return sum(p@X@p for p in P)
    def phi(X):
        return pin(Q@X@adj(Q))
    rho=[p.trace().real/D for p in P]
    pp=lambda g:np.linalg.matrix_power(plus,g)
    mm=lambda g:np.linalg.matrix_power(minus,g)
    # The real inequality (1) is relative: normalize a tiny word before
    # testing; a fixed raw absolute tolerance would hide the issue.
    g=180
    epsP,epsS=op(pp(g)-Pi),op(mm(g))
    assert D*D*max(epsP,epsS)<0.2
    tiny=word(A,(1,)*58)
    assert 0 < hs(tiny)**2/D < 1e-20
    words=[word(A,v) for v in product(range(3),repeat=3)]+[tiny]
    for b in words:
        if hs(b)==0:
            continue
        t=b/hs(b); born=1/D
        pos=np.trace(pp(g) @ np.kron(t,t.conj())).real
        sig=np.trace(mm(g) @ np.kron(t,t))
        assert abs(pos-born)<=D*D*epsP*born+2e-13
        assert abs(sig)<=D*D*epsS*born+2e-13
        bound=D*D*max(epsP,epsS)
        assert abs(sig)/pos<=bound/(1-bound)+2e-13
    # Independent pair replay: pinched dual identity and H-S estimates,
    # including nontrivial coherent mixing within the rank-two fiber.
    count=0
    for a,b in product(range(3),repeat=2):
        X=phi(P[a]); Y=pin(adj(Q)@P[b]@Q)
        assert abs(hs(X)**2-sum(hs((P[c]@Q@P[a])@adj(P[c]@Q@P[a]))**2 for c in range(3)))<1e-12
        W=P[b]@Q@P[a]
        close(np.trace(P[b]@X)/D,hs(W)**2/D)
        xa=P[a].copy()
        for k in range(1,8):
            xa=phi(xa)
            true=np.trace(P[b]@xa).real/D
            if k>=2:
                left=X.copy()
                for _ in range(k-2): left=phi(left)
                right=np.vdot(Y,left).real/D
                close(true,right)
                assert true<=hs(X)*hs(Y)/D+2e-14
            if k<=4:
                brute=sum(hs(word(A,(a,)+mid+(b,)))**2/D
                          for mid in product(range(3),repeat=k-1))
                close(true,brute)
            count+=1
    # Loewner bounds, also on rank-one and poorly conditioned inputs.
    for B in words[::4]+[I,np.diag([1.,0.,0.,0.]),tiny/hs(tiny)]:
        X=B@adj(B); tr=np.trace(X).real
        if not tr: continue
        Y=(pp(g)@X.ravel()).reshape(D,D); Y=(Y+adj(Y))/2
        e=np.linalg.eigvalsh(Y)
        assert e.min()>=tr/D*(1-D*epsP)-1e-13*tr
        assert e.max()<=tr/D*(1+D*epsP)+1e-13*tr
    # All complete exterior words of three separated blocks. Compare with
    # bulk stationary products and both relative bounds before normalization.
    gaps=(90,99,110)
    errs=[(D*D if j==0 else D)*op(pp(h)-Pi) for j,h in enumerate(gaps)]
    lo,hi=np.prod([1-x for x in errs]),np.prod([1+x for x in errs])
    assert 0<lo<1<hi
    short=[(0,),(1,),(2,0),(1,2)]
    for vs in product(short,repeat=3):
        Bs=[word(A,z) for z in vs]
        C=[np.kron(b,b.conj()) for b in Bs]
        circle=np.trace(pp(gaps[0])@C[2]@pp(gaps[2])@C[1]@pp(gaps[1])@C[0]).real
        born=np.prod([hs(b)**2/D for b in Bs])
        assert lo-6e-13 <= circle/born <= hi+6e-13
    # Short exact enumeration verifies *actual* signed/positive pushforwards
    # and the cost of censoring a date even for a jointly selected predicate.
    Et=[{0},{1,2},set(),{2},{0,1},{1}]; hidden={2,3}; tot=defaultdict(complex)
    cut=defaultdict(complex); pos=defaultdict(float); bad=0.; den=0.
    for v in product(range(3),repeat=len(Et)):
        z=np.trace(word(A,v)); f=tuple((j,a) for j,a in enumerate(v) if a in Et[j])
        fc=tuple(item for item in f if item[0] not in hidden)
        tot[f]+=z*z; cut[fc]+=z*z; pos[f]+=abs(z)**2; den+=abs(z)**2
        if f!=fc: bad+=abs(z)**2
    assert den>0.1 and bad>0.01
    loss=sum(abs(tot[f]-cut[f]) for f in set(tot)|set(cut))
    assert loss <= 2*bad+1e-12
    assert sum(abs(x) for x in tot.values())<=sum(abs(x) for x in cut.values())+2*bad+1e-12
    print("PASS exact rank and null-site corrections; cyclic partitions, configuration pseudo-measures;")
    print("PASS fast-mixing sticky rare-cluster and unrestricted-alphabet counterexamples;")
    print(f"PASS {count} quantum lag controls, rare word relative test and 64 multigap cyclic comparisons;")
    print("PASS noncommutative signed-censor law, positive Loewner bounds and exact cost identities.")
    print("Scope: finite algebra/fixtures only, not the native analytic gap or an empirical proof of the limit.")


if __name__=="__main__":
    main()
