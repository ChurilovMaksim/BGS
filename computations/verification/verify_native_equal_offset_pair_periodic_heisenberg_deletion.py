#!/usr/bin/env python3
"""Finite trace, scalar subtraction and endpoint arithmetic controls.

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
                direct=0j; all_raw=0j; nonzero_raw=0j
                for word in product(range(n),repeat=length):
                    B=np.eye(D,dtype=complex);Bfull=np.eye(d,dtype=complex)
                    for c in word:
                        B=Ps[c]@centered@B
                        Bfull=Pfull[c]@full@Bfull
                    direct+=np.trace(B@B)
                    raw=np.trace(Bfull@Bfull)
                    all_raw+=raw
                    if any(word):
                        nonzero_raw+=raw
                power=np.linalg.matrix_power(A,length)
                folded=np.trace(power[swap,:])
                zero=np.trace(np.linalg.matrix_power(Ps[0]@centered@Ps[0],2*length))
                raw_zero=np.trace(np.linalg.matrix_power(Pfull[0]@full@Pfull[0],2*length))
                errors=[abs(direct-folded),abs(all_raw-(1+folded)),abs(raw_zero-(1+zero)),
                        abs(nonzero_raw-(folded-zero))]
                e=max(errors); max_error=max(max_error,e); cases+=1
                require(e<3e-12,'exact folded trace and complete zero-word subtraction')
    return {'native_structure_proxy_cases':cases,'maximum_abs_trace_identity_error':max_error}


def endpoint_arithmetic():
    require(Q(1,32)+Q(1,16)<Q(1,2),'strict critical-cutoff contradiction margin')
    require(1-Q(1,64)**2>Q(1,4),'retained centered norm at least one-half')
    # The rank polynomial identity for larger integer dimensions.
    for n in range(1,500):
        require((n-1)**2+(n-1)*n*n==n**3-2*n+1,'rank polynomial identity')
    return 499


if __name__=="__main__":
    print(json.dumps({'trace':trace_controls(),'rank_cases':endpoint_arithmetic(),'status':'PASS'},sort_keys=True))
