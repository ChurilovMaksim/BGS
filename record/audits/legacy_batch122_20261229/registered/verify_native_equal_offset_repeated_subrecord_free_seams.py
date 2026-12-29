#!/usr/bin/env python3
"""Finite trace and scalar subtraction controls for arbitrary two free seams.

Generic physical unitary comparators test the exact folded repeated-half
identity; the actual native Heisenberg estimate is the analytical theorem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
from fractions import Fraction as Q
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def trace_controls():
    rng=np.random.default_rng(5158); max_error=0.; cases=0
    for n in (3,5):
        d=n*n
        offsets=(np.arange(n)[None,:]-np.arange(n)[:,None]).ravel()%n
        Pfull=[np.diag((offsets==c).astype(float)) for c in range(n)]
        # Orthonormal scalar and traceless diagonal basis via QR, then all
        # off-diagonal matrix units grouped by their coordinate offsets.
        z=np.column_stack([np.ones(n),np.eye(n)[:,:n-1]])
        q,_=np.linalg.qr(z)
        ids=np.flatnonzero(offsets==0)
        cols=[]
        for a in range(1,n):
            v=np.zeros(d,complex);v[ids]=q[:,a];cols.append(v)
        centered_offsets=[0]*(n-1)
        for c in range(1,n):
            for i in np.flatnonzero(offsets==c):
                v=np.zeros(d,complex);v[i]=1;cols.append(v);centered_offsets.append(c)
        basis=np.column_stack(cols); D=d-1
        require(np.linalg.norm(basis.conj().T@basis-np.eye(D),'fro')<1e-12,'orthonormal traceless coordinate basis')
        co=np.array(centered_offsets)
        Ps=[np.diag((co==c).astype(float)) for c in range(n)]
        pairs=[(i,j) for i in range(D) for j in range(D) if co[i]==co[j]]
        rank=len(pairs)
        require(rank==(n-1)**2+(n-1)*n*n==n**3-2*n+1,'exact folded equal-offset rank')
        index={p:i for i,p in enumerate(pairs)}
        swap=[index[(j,i)] for i,j in pairs]
        tensor_inds=np.array([i*D+j for i,j in pairs])
        for _ in range(3):
            U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            full=np.kron(U,U.conj())
            centered=basis.conj().T@full@basis
            A=np.kron(centered,centered)[np.ix_(tensor_inds,tensor_inds)]

            for length in (1,2,3):
                power=np.linalg.matrix_power(A,length)
                for r1,r2 in ((0,0),(1,0),(0,2),(1,3),(4,2)):
                    S1=np.linalg.matrix_power(centered,r1)
                    S2=np.linalg.matrix_power(centered,r2)
                    F1=np.linalg.matrix_power(full,r1)
                    F2=np.linalg.matrix_power(full,r2)
                    direct=0j; all_raw=0j; nonzero_raw=0j
                    for word in product(range(n),repeat=length):
                        B=np.eye(D,dtype=complex);Bfull=np.eye(d,dtype=complex)
                        for c in word:
                            B=Ps[c]@centered@B
                            Bfull=Pfull[c]@full@Bfull
                        direct+=np.trace(S2@B@S1@B)
                        raw=np.trace(F2@Bfull@F1@Bfull)
                        all_raw+=raw
                        if any(word):
                            nonzero_raw+=raw
                    # (PV)^d has nonzero *rows* only in the equal-offset range,
                    # but has generally nonzero columns outside that range;
                    # after a noncommuting seam, use its full matrix.
                    pairwise=np.kron(centered,centered)
                    pv=np.zeros_like(pairwise);pv[tensor_inds,:]=pairwise[tensor_inds,:]
                    full_pow=np.linalg.matrix_power(pv,length)
                    seam=np.kron(S2,S1)
                    swap_full=np.array([j*D+i for i in range(D) for j in range(D)])
                    folded=np.trace((seam@full_pow)[swap_full,:])
                    B0=np.linalg.matrix_power(Ps[0]@centered,length)
                    F0=np.linalg.matrix_power(Pfull[0]@full,length)
                    zero=np.trace(S2@B0@S1@B0)
                    raw_zero=np.trace(F2@F0@F1@F0)
                    errors=[abs(direct-folded),abs(all_raw-(1+folded)),abs(raw_zero-(1+zero)),
                            abs(nonzero_raw-(folded-zero)),
                            np.linalg.norm(full_pow[tensor_inds,:][:,tensor_inds]-power,'fro')]
                    e=max(errors); max_error=max(max_error,e); cases+=1
                    require(e<3e-11,'arbitrary free seams folded trace and complete zero-subrecord subtraction')
    return {'native_structure_proxy_cases':cases,'maximum_abs_trace_identity_error':max_error}


if __name__=="__main__":
    print(json.dumps({'trace':trace_controls(),'status':'PASS'},sort_keys=True))
