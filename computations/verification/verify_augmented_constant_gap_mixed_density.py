"""Finite arbitrary mixed density angular positivity and closed-pulse budgets.

This checks the order-zero factorization on non-diagonal inputs, exact partial
identity insertion and polynomial closure / superpolynomial moment budgets.
It is not a finite numerical proof of the dimension-uniform spectral gap.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from math import ceil, log
from itertools import product
import numpy as np
from scipy import sparse


def angular(n,r):
    a=np.arange(n)-n//2
    x,y=np.meshgrid(a,a,indexing='ij')
    rad=np.sqrt(x*x+y*y)
    # Smooth cutoff: b=0 outside [r,3r], 1 near 2r and C∞ at endpoints.
    u=(rad-r)/(2*r)
    b=np.zeros_like(rad);mask=(u>0)&(u<1)
    b[mask]=np.exp(4-1/(u[mask]*(1-u[mask])))
    ux=np.divide(x,rad,out=np.zeros_like(rad),where=rad>0)
    uy=np.divide(y,rad,out=np.zeros_like(rad),where=rad>0)
    f={(0,0):np.ones_like(rad),(1,0):.2*ux+.1j,(0,1):.3*uy-.05j}
    ids=np.arange(n*n)
    def quant(h):
        rows=[];cols=[];vals=[]
        for (p,q),value in h.items():
            src=((x+n//2-p)%n)*n+(y+n//2-q)%n;src=src.ravel();z=value.ravel()
            use=abs(z)>0
            rows.extend(ids[use]);cols.extend(src[use]);vals.extend(z[use])
        return sparse.csr_matrix((vals,(rows,cols)),shape=(n*n,n*n))
    B=quant({k:b*v for k,v in f.items()})
    positive=B.conj().T@B
    coeffs={}
    for (p,q),fl in f.items():
        for (s,t),fk in f.items():
            k=(p-s,q-t);coeffs[k]=coeffs.get(k,0)+fl*fk.conjugate()
    A=quant({k:b*b*v for k,v in coeffs.items()})
    E=A-positive
    # Schur estimate without a dense matrix or a selected pure input.
    bound=np.sqrt(np.max(np.asarray(abs(E).sum(axis=0)))*np.max(np.asarray(abs(E).sum(axis=1))))
    rng=np.random.default_rng(n+r)
    vec=[]
    # Genuinely coherent sparse states in the annulus and one exterior row.
    w=(n//2+2*r)*n+n//2
    for _ in range(8):
        v=np.zeros(n*n,complex)
        idx=[w,w+n,w+1,rng.integers(0,n*n)]
        v[idx]=rng.normal(size=4)+1j*rng.normal(size=4);v/=np.linalg.norm(v)
        vec.append(v)
    # Positive trace-one, not diagonal; only evaluate low-rank vectors.
    got=np.mean([np.vdot(v,A@v) for v in vec])
    exact=np.mean([np.linalg.norm(B@v)**2 for v in vec])
    diag=np.mean([np.sum(abs(v)**2*A.diagonal()) for v in vec])
    assert abs(got-exact)<=bound+1e-12
    assert exact>=0 and abs(got-diag)>1e-5
    # The *radial* chord cutoff, unlike A, is an exact diagonal observable.
    assert abs(np.mean([np.vdot(v,b.ravel()**2*v).real for v in vec])
               -np.sum(np.mean([abs(v)**2 for v in vec],axis=0)*b.ravel()**2))<1e-12
    print(f"PASS arbitrary mixed coherent density N={n}, annulus R={r}: all-state Schur factorization error {bound:.5g}.")
    return bound


def exact_budgets():
    for denom in range(2,30):
        for a,b in product(range(1,denom+1),repeat=2):
            c=Fraction(a,denom); loss=Fraction(b,denom)
            reduced=min(Fraction(1),loss/c)
            assert c*reduced<=loss
    # At d=C log²(2N), full closure relative error only needs small polynomial
    # magnitude; the moment factor N² θ^d has superpolynomial decay.
    C=200;c1=.03;c2=.08
    for q in (10,30,100,300):
        logn=q*log(41)
        d=ceil(C*(logn+log(2))**2)
        log_rel=2*logn-c1*d/(logn+log(2))
        log_moment=2*logn-c2*d
        assert log_rel< -log(2)
        assert log_moment < -40*logn
    print("PASS exact stripping-loss normalization and separate full-closure versus moment exponential budgets.")


if __name__=="__main__":
    vals=[angular(n,r) for n,r in ((61,5),(121,10),(241,20))]
    assert vals[0]>vals[1]>vals[2]
    exact_budgets()
    print("Scope: arbitrary mixed-state finite kernels, not a BGS solution.")
