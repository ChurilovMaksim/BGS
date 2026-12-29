"""Finite numerical controls and native-scope guard for rank-one phase de-averaging.

Run: python3 rank_one_pin_control.py    (NumPy only)
Finite tests do not establish the weak law or any conclusion for the literal U_N.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
from itertools import product
from math import floor, pi, sqrt
import numpy as np


def near(x, y, tol=1e-10):
    error = float(np.max(np.abs(np.asarray(x) - np.asarray(y))))
    assert error <= tol, (error, tol)
    return error


def rank_one(lam, weights, s):
    e = np.sqrt(weights)
    return np.diag(lam) + np.expm1(2j*pi*s)*np.outer(e, e*lam)


def compression(lam, weights):
    e = np.sqrt(weights)
    Q = np.linalg.qr(e[:, None], mode="complete")[0][:, 1:]
    return Q.conj().T @ (lam[:, None]*Q)


def traces(lam, m):
    return sum(z**m for z in lam)


def phase_data(lam, weights):
    N = len(lam)
    zeta = np.linalg.eigvals(compression(lam, weights))
    assert max(map(abs, zeta), default=0) < 1
    eta = (-1)**(N+1)*np.prod(lam)

    def F(x):
        z = np.exp(-2j*pi*x/N)
        return x - np.angle(eta)/(2*pi) + np.angle(1-zeta*z).sum()/pi

    def density(x):
        z = np.exp(-2j*pi*x/N)
        return (1 + sum((1-abs(q)**2)/abs(z-np.conj(q))**2 for q in zeta))/N

    return zeta, F, density


def interval_count(xs, n, u, v):
    return int(np.sum(np.floor((v-xs)/n) - np.floor((u-xs)/n)))


def phase_coverage(arcs):
    parts = []
    for lo, hi in arcs:
        assert hi >= lo
        if hi-lo >= 1:
            return 1.
        hi = (lo % 1) + (hi-lo)
        lo %= 1
        parts.append((lo, min(1., hi)))
        if hi > 1:
            parts.append((0., hi-1))
    coverage, right = 0., 0.
    for left, end in sorted(parts):
        if end > right:
            coverage += end - max(right, left)
            right = end
    return coverage


def run():
    N = 7
    angles = np.array([.021, .133, .298, .464, .541, .712, .891])
    weights = np.array([1., 3., 2., 4., 1., 6., 3.])/20
    lam = np.exp(2j*pi*angles)
    zeta, F, density = phase_data(lam, weights)
    np.testing.assert_allclose(sum(weights), 1)
    p = lambda z, eig: np.prod(1-z*eig)
    for z, s in product([.21+.17j, -.55+.13j, -.43j], [0., .18, .54, .97]):
        g = np.sum(weights/(1-z*lam))
        b = 1-1/g
        eig = np.linalg.eigvals(rank_one(lam, weights, s))
        near(g, p(z,zeta)/p(z,lam))
        near(p(z,eig), p(z,zeta)*(1-np.exp(2j*pi*s)*b))
    for x in [-5.7, -.83, 0, 1.15, 2.98, 8.44]:
        near(F(x+N)-F(x),N)
        near((F(x+1e-5)-F(x-1e-5))/(2e-5),density(x),3e-8)
    # Independent eigensolvers verify the physical orientation and rank-one motion.
    # Includes seam crossings, multiple periods, and negative interval endpoints.
    X = lambda s: np.sort(N*(np.angle(np.linalg.eigvals(rank_one(lam, weights, s)))/(2*pi)%1))
    for s, d in [(.15,.021),(.38,.37),(.95,.12)]:
        xs, ys = X(s), X(s+d)
        ys2 = np.r_[ys, ys+N]
        displacement = ys2[np.searchsorted(ys2,xs)]-xs
        assert min(displacement) >= 0
        near(sum(displacement), N*d)
        for x in xs:
            near(F(x)-s, round(F(x)-s))
        for lo,hi in [(-.98,.49),(.213,.89),(1.347,2.218),(6.971,15.151)]:
            assert interval_count(xs,N,lo,hi) == floor(F(hi)-s)-floor(F(lo)-s)
    # Positive shared-phase void and Laplace predictions from exterior increments,
    # including disjoint correlated windows. Direct average uses eigensystems only.
    T, windows, coefs = 2.137, [(-.37,.11),(.22,.74),(1.16,1.42)], [0.55,0.87,1.32]
    arcs = [(F(T+u)-F(T),F(T+v)-F(T)) for u,v in windows]
    void_exact = 1-phase_coverage(arcs)
    breaks = sorted({0.,1.}.union({(-x)%1 for pair in arcs for x in pair}))
    lap_exact = 0.
    for l,r in zip(breaks,breaks[1:]):
        h=.5*(l+r)
        lap_exact += (r-l)*np.exp(-sum(c*(floor(v+h)-floor(u+h))
                                        for (u,v),c in zip(arcs,coefs)))
    L=1031
    direct = [[interval_count(X((i+.271)/L),N,T+l,T+r)
               for l,r in windows] for i in range(L)]
    direct = np.asarray(direct)
    near(np.mean(direct.sum(axis=1)==0),void_exact,2*len(windows)/L)
    near(np.exp(-direct@np.array(coefs)).mean(),lap_exact,2*len(windows)/L)
    # Very different output under bogus independent rounding.
    clock_arcs=[(0.,.25),(1.,1.25)]
    near(1-phase_coverage(clock_arcs),.75)
    near(np.prod([1-(r-l) for l,r in clock_arcs]),.5625)
    assert 1-phase_coverage([(0.,1.17)])==0
    # Analytic expansion coefficients of B=(q-p)/q from the independent matrices.
    M=65
    q=np.pad(np.poly(zeta),(0,1))
    h=q-np.poly(lam)
    coeff=np.zeros(M+1,dtype=complex)
    for n in range(1,M+1):
        coeff[n]=((h[n] if n<len(h) else 0) -
                  sum(q[j]*coeff[n-j] for j in range(1,min(n+1,len(q)))))
    powers=[np.r_[1+0j,np.zeros(M)]]
    for k in range(1,M+1):
        powers.append(np.convolve(powers[-1],coeff)[:M+1])
    powers=np.asarray(powers)
    m=np.arange(1,M+1)
    ztrace=traces(zeta,m)
    band=np.sqrt(16*np.maximum(0,1-4*np.abs(m/N-1.5))**2)/N
    for s in [.017,.171,.513,.89]:
        a=np.exp(2j*pi*s)
        eig=np.linalg.eigvals(rank_one(lam,weights,s))
        actual=traces(eig,m)
        for cutoff in [1,3,7,M]:
            src=sum(a**k/k*powers[k,1:] for k in range(1,cutoff+1))
            pred=ztrace+m*src
            assert np.linalg.norm((actual-pred)*band) <= 6/sqrt(cutoff)+1e-10
            if cutoff==M:
                near(actual,pred,2e-11)
    # All-clock covariance: analytic upper bound for omitted tail,
    # |d_m|<=2N-1 and sum_{m>H}m^-2<=1/H.
    H=40000; m=np.arange(1,H+1)
    za=traces(zeta,m)
    vals={s:traces(np.linalg.eigvals(rank_one(lam,weights,s)),m)-za
          for s in [0.,.5,.57]}
    tail=(2*N-1)**2/H
    for d in vals.values():
        near(np.sum(abs(d/m)**2),pi*pi/6,tail+2e-9)
    near(np.sum(vals[0.]*vals[.5].conj()/m**2),-pi*pi/12,tail+2e-9)
    for u,v in [(.57,0.),(.5,.57)]:
        delta=2*pi*((u-v)%1)
        near(np.sum(abs((vals[u]-vals[v])/m)**2),delta*(2*pi-delta)/2,
             4*N*N/H+2e-9)
    # Exact rational bracket for matching the annealed scalar while physical pin is zero.
    def mean(r): return 8*r**6 + 72*r**2*(1-r**2)**2
    assert mean(Fraction(1,5)) < Fraction(8,3) < mean(Fraction(1,4))
    a=np.exp(2j*pi*np.arange(23)/23)
    for r in [.2,.25,.5]:
        p3=r**3*(1-a)**3+3*a*r*(1-a)
        near(4*np.mean(abs(p3)**2),mean(r))
        near(p3[0],0)
    # Cross-check the 2M-clock polynomial using actual dense matrices at M=4.
    M=4; n=2*M; r=.5
    lam=np.exp(2j*pi*np.arange(n)/n)
    weights=(1-r*(-1.)**np.arange(n))/n
    for s in [0.,.25,.5,.677]:
        a=np.exp(2j*pi*s); eig=np.linalg.eigvals(rank_one(lam,weights,s))
        for m0 in range(1,2*n):
            if m0%M:
                near(traces(eig,m0),0)
        near(traces(eig,3*M),M*(r**3*(1-a)**3+3*a*r*(1-a)))
        if s in [0.,.5]:
            xs=np.sort(n*(np.angle(eig)/(2*pi)%1))
            gaps=np.r_[np.diff(xs),xs[0]+n-xs[-1]]
            near(np.maximum(gaps-1,0).sum()/n,0 if not s else 1/6)
    print("rank-one Clark controls passed: determinants, winding, transport,"
          " shared-phase counts/Laplace/void, H2 covariance, finite returns,"
          " and matched-scalar counterfamily")
    print("No literal native annealed law or pinned canonical value was tested.")


if __name__=="__main__":
    run()
