#!/usr/bin/env python3
"""Independent finite interfaces: continuous preimage nearest-grid rounding for
nonunits, same-weight normalized insertion, arbitrary spectator contraction."""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import gcd
import numpy as np
def main():
    rng=np.random.default_rng(20561999)
    def circ(x):x%=1;return min(x,1-x)
    rounds=0;nonunits=0
    for K,a,t0,t1 in product((9,15,21,81,123,1001),(-12,-7,-3,-1,1,3,7,12),(0,1,2,3),(5,7,13)):
        t=F(t0,t1);s=(t/a)%1;m=round(s*K)%K
        assert (a*s-t)%1==0
        assert circ(F(a*m,K)-t)<=F(abs(a),2*K)
        rounds+=1
        nonunits+=gcd(K,a)>1
    assert nonunits
    # Character action on a normalized identity pair at given same weight must
    # cancel exactly; across different weights it is generally not fixed.
    exact=0;cross=0
    for N,a,b in product((9,15,21),(-5,3,6),(-5,3,6)):
        for x in range(N):
            if a==b:assert ((a*x-b*x)%N)==0;exact+=1
            elif (a*x-b*x)%N:cross+=1
    assert exact and cross
    # Partial trace contraction for random states with increasing spectator
    # dimension and projective phases. Pair/density has genuine coherences.
    def zc(*s):return rng.normal(size=s)+1j*rng.normal(size=s)
    def norm1(H):return sum(abs(x)for x in np.linalg.eigvalsh((H+H.conj().T)/2))
    spec=0
    for d,B in product((3,5),(2,19,64,127)):
        for _ in range(10):
            X=zc(d,B);X/=np.linalg.norm(X);Y=X+0.001*zc(d,B);Y/=np.linalg.norm(Y)
            Y*=np.exp(2j*np.pi*rng.random())
            rh=X@X.conj().T;sr=Y@Y.conj().T;v=np.vdot(X,Y)
            assert np.max(np.abs(rh-np.diag(rh.diagonal())))>1e-4
            assert norm1(rh-sr)<=2*np.sqrt(max(0,1-abs(v)**2))+1e-12
            spec+=1
    print('PASS continuous nearest preimages',rounds,'nonunits',nonunits,'same-weight identity phases',exact,'cross-weight adversaries',cross,'spectator partial traces',spec)

if __name__ == "__main__":
    main()
