#!/usr/bin/env python3
"""Independent finite mixed-transfer and perturbation-budget tests.
Uses generic finite unitary fixtures for the matrix algebra, not the
actual native asymptotic gap; the latter is TRACE-2053."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools
from fractions import Fraction as F
import numpy as np
import json

def main():
    rng=np.random.default_rng(20261228)
    def kronall(xs):
        a=xs[0]
        for b in xs[1:]: a=np.kron(a,b)
        return a
    def tensor(a,b,r):
        return kronall([a]*r+[b.conj()]*r)
    def fixture(n,r):
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        # Balanced permutation invariant vectors in positive-then-negative
        # standard tensor ordering, projected directly rather than via twirl.
        labels=list(itertools.product(range(n),repeat=2*r))
        perms=list(itertools.permutations(range(r)))
        X=np.stack([np.array([all(z[i]==z[r+perm[i]] for i in range(r)) for z in labels],dtype=complex) for perm in perms],axis=1)
        ix=[i for i,z in enumerate(labels) if (sum(z[:r])-sum(z[r:]))%n==0]
        H=np.linalg.qr(X[ix])[0]
        Pi=H@H.conj().T
        Pind=np.ix_(ix,ix)
        B0=tensor(U,U,r)[Pind]
        C0=(np.eye(len(ix))-Pi)@B0@(np.eye(len(ix))-Pi)
        theta=np.linalg.norm(C0,2)
        assert theta<1-1e-8, (n,r,theta)
        assert np.linalg.norm(B0@H-H)<1e-10
        D=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));D=(D+D.conj().T)/2
        D-=np.trace(D)/n*np.eye(n);D/=np.linalg.norm(D,2)
        vals,vecs=np.linalg.eigh(D)
        slots=[]
        for i in range(2*r):
            pieces=[np.eye(n,dtype=complex)]*(2*r)
            pieces[i]=D if i<r else -D.conj()
            slots.append(kronall(pieces)[Pind])
            assert np.linalg.norm(H.conj().T@slots[-1]@H)<2e-12
        checks=0
        worst=0.
        # All actual mixed choices, including unequal positive/negative
        # assignments, so individual-slot first-order cancellation is tested.
        for eps in (0.008,0.004,0.002):
            V=U@(vecs*np.exp(1j*eps*vals))@vecs.conj().T
            for pattern in itertools.product((0,1),repeat=2*r):
                R=kronall([(V if a else U) if i<r else (V if a else U).conj() for i,a in enumerate(pattern)])
                B=R[Pind]
                assert np.linalg.norm(B,2)<=1+1e-10
                a=np.linalg.norm(H.conj().T@B@H-np.eye(len(perms)),2)
                assert a<=.5*(sum(pattern)*eps)**2+1e-10
                # Near-one part must be quadratically, not linearly, close.
                eig=np.linalg.eigvals(B)
                near=eig[np.abs(eig-1)<(1-theta)/4]
                assert len(near)==len(perms)
                rest=eig[np.abs(eig-1)>=(1-theta)/4]
                rho=(1+theta)/2
                assert np.abs(rest).max(initial=0)<=rho+1e-10
                drift=np.max(np.abs(near-1))
                # Direct block estimate ||A||+||E|| ||F||/dist(center,C)
                DPi=np.eye(len(ix))-Pi
                E=np.linalg.norm(H.conj().T@B@DPi,2);Fv=np.linalg.norm(DPi@B@H,2)
                Cnorm=np.linalg.norm(DPi@B@DPi,2)
                bound=a+E*Fv/(np.min(np.abs(near))-Cnorm)
                assert drift<=bound+2e-10
                worst=max(worst,drift/eps**2)
                for m in (1,5,19):
                    tr=np.trace(np.linalg.matrix_power(B,m))
                    assert abs(tr-sum(eig**m))<1e-8
                    assert abs(tr-len(perms))<=len(perms)*m*bound+(len(ix)-len(perms))*rho**m+1e-8
                    checks+=1
        # Negative control: uncentered scalar D in a single positive slot
        # indeed fails cancellation and moves the invariant eigenvalues linearly.
        eps=.002; V=np.exp(1j*eps)*U
        pattern=(1,)+(0,)*(2*r-1)
        B=kronall([V]+[U]*(r-1)+[U.conj()]*r)[Pind]
        assert np.linalg.norm(H.conj().T@B@H-np.eye(len(perms)))>=eps/2
        return (n,r,theta,checks,worst)
    fixtures=[fixture(5,1),fixture(5,2)]
    # All exponent inequalities for admissible rational alpha,beta.
    exponents=0
    for a in range(51,100):
        alpha=F(a,100)
        for b in range(1,34):
            beta=F(b,100)
            if beta<(2*alpha-1)/3:
                assert 1+3*beta-2*alpha<0
                assert 2+5*beta-4*alpha<0
                assert 1+2*beta-2*alpha<0
                exponents+=1
    # Exact scalar determinant centering and unbiased adjacent rounding
    # of rational angles expressed as turns. These checks do not prove
    # the stochastic existence/concentration estimates.
    rounding=0
    for T in (5,17,43):
        for j in range(-200,201):
            x=F(j,211)
            z=x*T
            lo=z.numerator//z.denominator
            p=z-lo
            d0=F(lo,T)-x;d1=F(lo+1,T)-x
            assert (1-p)*d0+p*d1==0
            assert max(abs(d0),abs(d1))<=F(1,T)
            rounding+=1
    for n in (3,5,11):
        vals=[F((i*i+2)%13,37) for i in range(n)]
        mean=sum(vals)/n
        assert sum(x-mean for x in vals)==0
    print(json.dumps({"result":"PASS","finite_transfer_fixtures":fixtures,
                      "prefix_exponent_checks":exponents,"exact_centered_rounding_examples":rounding,
                      "negative_control":"uncentered scalar first-order drift",
                      "scope":"finite generic algebra only"},sort_keys=True))

if __name__ == "__main__":
    main()
