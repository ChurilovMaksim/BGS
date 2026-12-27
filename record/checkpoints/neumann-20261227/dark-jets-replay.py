#!/usr/bin/env python3
"""Independent finite guards. No downloaded data; never constructs U_{41^31}.
Quick stdlib rational/low-clock tests by default; --numeric adds NumPy/SciPy.
The random simulations are synthetic consistency checks, not native evidence.
"""
from fractions import Fraction as F
from math import comb, factorial
import sys


def rise(x, n):
    y = 1
    for j in range(n):
        y *= x + j
    return y


def haar_hs(N, r, m):
    d = N-r
    if m == 0:
        return F(d)
    return sum(F((d+m-1-2*k)*rise(d-k,r), m*rise(d+m-k,r))
               for k in range(min(m,d)))


def main():
    rows = [
        (31, 1, 50, 5, F(1, 1600), F(3,10**5)*249*F(5,41), F(26134,10**5)),
        (31, 1, 80, 7, F(1, 1600), F(3,10**5)*249*F(5,41), F(7133,10**5)),
        (31, 2, 30, 3, F(1, 1600), F(3,10**5)*249*F(5,41), F(13068,10**5)),
        (32, 1, 5, 5, F(1, 200), F(122,1000), F(23741,10**5)),
        (32, 1, 7, 5, F(1, 200), F(122,1000), F(12460,10**5)),
    ]
    for n,r,t,q,eps,D,guard in rows:
        err=2*(2*F(22,7)*eps*F(41,5)*t)**q/factorial(q)
        mass=1-D-r*q*F(5,41); floor=mass*(1-err)**2
        assert 0<err<1 and mass>0 and floor>guard
        print(f"n={n}, r={r}, t={t}, q={q}: strict lower {float(floor):.12f}")
    assert F(31,81000) < F(13068,10**5)/341
    assert F(31,81000)/F(13068,10**5) < F(293,10**5)
    for N in range(2,14):
        for r in range(1,N):
            d=N-r
            assert haar_hs(N,r,1)==F(d*d,N)
            assert haar_hs(N,r,2)==F(d**3+d,N*N-1)-F(2*d*d,N*(N*N-1))
            for m in range(1,13):
                assert 0<=haar_hs(N,r,m)<=haar_hs(N,r,m-1)
                if d==1: assert haar_hs(N,r,m)==F(factorial(m),rise(N,m))
                if m>=2*N and N>=2*r:
                    assert haar_hs(N,r,m)/N>=F(1,4*6**r)*F(N,m)**r
                assert haar_hs(N,r,m)/N <= (1+F(N,m))*F(N,m)**r/(r+1)
    for r in range(1,8):
        for x in range(100):
            for K in range(1,15):
                tail=sum(max(x-r*q,0) for q in range(K,x//r+1))
                assert (x*x if x>=2*r*K else 0)<=8*r*tail
    print("Rational guards, integer tails, m=1,2 Weingarten, scalar and monotonic checks passed.")
    if "--numeric" not in sys.argv:
        return
    import numpy as np
    from scipy.linalg import null_space
    from numpy.random import default_rng
    rng=default_rng(274133)
    for N,r,ms in [(4,1,[1,3,7,22]),(7,2,[2,6,13,35]),(8,3,[4,11,26,50])]:
        d=N-r;rep=12000
        X=rng.standard_normal((rep,N,N))+1j*rng.standard_normal((rep,N,N))
        U,R=np.linalg.qr(X)
        diag=np.diagonal(R,axis1=-2,axis2=-1);U*= (diag/np.abs(diag))[:,None,:]
        A=U[:,:d,:d]
        for m in ms:
            V=np.linalg.matrix_power(A,m); res=np.sum(np.abs(V)**2,axis=(1,2))
            mean=res.mean();se=res.std(ddof=1)/rep**.5; truth=float(haar_hs(N,r,m))
            print((N,r,m),"theory",round(truth,7),"simulation",round(mean,7),
                  "standard errors",round((mean-truth)/se,3))
            assert abs(mean-truth)<5*se
    rng=default_rng(274133);best=0.; cases=0
    for N,r,d,q,m in [(17,2,9,3,14),(21,2,12,4,12),(23,3,13,3,10),
                        (19,1,7,3,2),(27,1,12,4,27)]:
        for j in range(10):
            phase=np.r_[rng.uniform(-.02,.02,d),rng.uniform(.5,5.7,N-d)]
            U=np.diag(np.exp(1j*phase))
            V=np.linalg.qr(rng.standard_normal((N,r))+1j*rng.standard_normal((N,r)))[0]
            Q=np.eye(N)-V@V.conj().T;A=Q@U@Q
            dlt=np.linalg.norm(U[:d,:d]-np.eye(d),2);v=np.diagonal(U[:d,:d])-1
            M=np.vstack([V[:d].conj().T*(v[None,:]/dlt)**k for k in range(q)])
            W=np.pad(null_space(M),((0,N-d),(0,0)))
            assert W.shape[1]>=d-r*q
            for k in range(q):
                assert np.linalg.norm(np.linalg.matrix_power(A-np.eye(N),k)@W -
                    np.linalg.matrix_power(U-np.eye(N),k)@W,2) <2e-12
            error=np.linalg.norm(np.linalg.matrix_power(A,m)@W-
                                 np.linalg.matrix_power(U,m)@W,2)
            limit=2*comb(m,q)*dlt**q
            assert error<=limit+3e-12
            if limit: best=max(best,error/limit)
            cases+=1
    print(cases,"synthetic dark-jet tests; max ratio",best)


if __name__=="__main__":
    main()
