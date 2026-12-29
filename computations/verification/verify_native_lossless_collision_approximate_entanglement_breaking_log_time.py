#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite square partition, bistochastic completion, rank-one Kraus and Choi controls."""
import json
import numpy as np
rng=np.random.default_rng(20261230)
partition_checks=0
for n in (3,5,8):
    z=rng.normal(size=(2*n,n))+1j*rng.normal(size=(2*n,n)); V=np.linalg.qr(z)[0]
    symbols=rng.uniform(size=(4,2*n));symbols/=np.sqrt((symbols**2).sum(axis=0))
    A=[V.conj().T@np.diag(a)@V for a in symbols]
    S=sum(a@a for a in A);vals,U=np.linalg.eigh(np.eye(n)-S)
    assert vals.min()>-1e-12
    A0=(U*np.sqrt(np.maximum(vals,0)))@U.conj().T
    assert np.linalg.norm(S+A0@A0-np.eye(n),2)<1e-10
    K=A+[A0]
    assert np.linalg.norm(sum(k@k.conj().T for k in K)-np.eye(n),2)<1e-10
    partition_checks+=1

choi_checks=0; rowcol_checks=0
for n in (3,5,8):
    for _ in range(8):
        vectors=rng.normal(size=(2*n,n))+1j*rng.normal(size=(2*n,n))
        S=vectors.conj().T@vectors;lam,U=np.linalg.eigh(S);V=vectors@(U*(lam**-.5))@U.conj().T
        out=rng.normal(size=(2*n,n))+1j*rng.normal(size=(2*n,n));out/=np.linalg.norm(out,axis=1)[:,None]
        K=[np.outer(out[i],V[i]) for i in range(2*n)]
        assert np.linalg.norm(sum(k.conj().T@k for k in K)-np.eye(n),2)<1e-10
        J=sum(np.outer(k.ravel(order='F'),k.ravel(order='F').conj()) for k in K)
        H=sum(np.kron(k,k.conj()) for k in K)
        assert abs(np.linalg.norm(J,'fro')-np.linalg.norm(H,'fro'))<1e-10
        assert np.linalg.norm(J,'fro')**2<=n+1e-10
        choi_checks+=1
        # Explicit row-column Cauchy bound for arbitrary tensor differences.
        D=[.001*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))) for _ in K]
        T=sum(np.kron(d,k.conj()) for d,k in zip(D,K))
        bd=np.sqrt(np.linalg.norm(sum(d@d.conj().T for d in D),2)*np.linalg.norm(sum(k.conj().T@k for k in K),2))
        assert np.linalg.norm(T,2)<=bd+1e-10
        rowcol_checks+=1
print(json.dumps({'square_partition_bistochastic_checks':partition_checks,'rank_one_choi_purity_checks':choi_checks,
 'row_column_tensor_checks':rowcol_checks,'scope':'finite channel algebra only; not semiclassical aggregate proof'},sort_keys=True, indent=2))
