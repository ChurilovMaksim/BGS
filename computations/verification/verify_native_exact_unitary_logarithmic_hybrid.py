#!/usr/bin/env python3
"""Finite fourth-wave Wick/functional-calculus controls.
Arbitrary correlated proper complex Gaussian matrix model (exact Wick sums;
not independent entries), and numerical finite Hermitian unitary checks.
Not actual Gibbs, packet, or native spectral simulation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
import numpy as np
from scipy.linalg import expm


def require(ok,label):
    if not ok:
        raise ValueError(label)


def exact_wick():
    # Integer real coefficient matrices for a proper complex Gaussian series;
    # all Gaussian contractions are evaluated exactly by their two pairings.
    mats=[np.array(x,dtype=np.int64) for x in [
        [[1,2,0],[0,-1,1],[3,0,1]],
        [[0,1,-1],[2,0,1],[0,2,0]],
        [[1,0,3],[-1,2,0],[0,1,-1]]]]
    d=3
    left=sum(M@M.T for M in mats)
    right=sum(M.T@M for M in mats)
    pairing1=sum(int(np.trace((A.T@A)@(B.T@B))) for A,B in product(mats,repeat=2))
    pairing2=sum(int(np.trace((A.T@B)@(B.T@A))) for A,B in product(mats,repeat=2))
    direct_left=int(np.trace(left@left))
    direct_right=int(np.trace(right@right))
    require(pairing1==direct_right and pairing2==direct_left,
            "exact correlated Gaussian fourth-moment two-pairing identity")
    return [pairing1,pairing2,d*(pairing1+pairing2)]


def norm2d(A): return np.linalg.norm(A,"fro")/np.sqrt(len(A))


def functional_calculus():
    rng=np.random.default_rng(81425)
    max_d=0.;max_t=0.
    for n in (2,4,7):
        for _ in range(10):
            B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            B=B+B.conj().T; B=B/norm2d(B)
            K=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            K=K+K.conj().T
            W=expm(1j*K)
            for theta in (.01,.05,.1,.4):
                V=expm(1j*theta*B)
                require(norm2d(V.conj().T@V-np.eye(n))<1e-12,"exact unitary finite check")
                dd=norm2d(W@V@W.conj().T-V)/(theta*norm2d(W@B@W.conj().T-B))
                tt=norm2d(V-np.eye(n)-1j*theta*B)/(theta**2*norm2d(B@B)/2)
                max_d=max(max_d,dd);max_t=max(max_t,tt)
                require(dd<=1+1e-12 and tt<=1+1e-12,"Duhamel and Taylor controls")
    # Block-flip B has zero identity/off-diagonal projection overlap.
    B=np.array([[0,1],[1,0]],dtype=complex)
    for theta in (.01,.1,.25):
        V=expm(1j*theta*B)
        nonpair=V-np.diag(np.diag(V))
        mass=norm2d(nonpair)**2
        require(mass>=theta**2/4 and mass<=theta**2+1e-14,
                "finite rotation nontrivial off-block mass and squared upper")
        require(abs(mass-np.sin(theta)**2)<1e-14,"exact block rotation diagnostic")
    return [max_d,max_t]


if __name__=="__main__":
    print(json.dumps({"wick_integer_pairings_scaled_sum":exact_wick(),
                      "max_finite_Duhamel_Taylor_ratios":functional_calculus(),
                      "status":"PASS"},sort_keys=True))
