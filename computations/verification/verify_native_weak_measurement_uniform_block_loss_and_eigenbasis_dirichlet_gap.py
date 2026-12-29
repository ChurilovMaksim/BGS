#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite contraction duality and exact Kraus Dirichlet fixture checks."""
import json
import numpy as np
rng=np.random.default_rng(20261230)
energy_checks=0
for n in (3,6,9):
    for r in (3,8,15):
        ds=[]
        for _ in range(r):
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));u=np.linalg.qr(z)[0]
            ds.append((u*rng.uniform(size=n))@u.conj().T)
        x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x)
        strong=x.copy()
        for d in ds:strong=(np.eye(n)-d)@strong
        delta=1-np.linalg.norm(strong)**2
        H=sum(np.vdot(x,d@x).real for d in ds)
        assert H+1e-12>=delta/4
        for eps in (.001,.05,.3,.9,1.):
            weak=x.copy();forward=0.0
            for d in ds:
                forward+=np.vdot(weak,d@weak).real
                weak=(np.eye(n)-eps*d)@weak
            loss=max(0.,1-np.linalg.norm(weak)**2)
            assert eps*forward<=loss+1e-12
            assert np.linalg.norm(weak-strong)<=(1-eps)*np.sqrt(loss/eps)+1e-10
            if np.linalg.norm(strong)<=.5:assert loss+1e-12>=eps/16
            energy_checks+=1

# Exact algebra of diagonal overlap Dirichlet with a finite bistochastic family.
diag_checks=0
for n in (3,5,8):
    for _ in range(5):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));u=np.linalg.qr(z)[0]
        vals=rng.uniform(size=(3,n));vals/=np.sqrt((vals**2).sum(axis=0))
        A=[(u*v)@u.conj().T for v in vals]
        P=sum(abs(a)**2 for a in A)
        assert np.max(abs(P.sum(axis=0)-1))<1e-10 and np.max(abs(P-P.T))<1e-10
        x=rng.normal(size=n)+1j*rng.normal(size=n);x-=x.mean();X=np.diag(x)
        d1=sum(np.linalg.norm(a@X-X@a,'fro')**2 for a in A)/2
        d2=np.sum(P*abs(x[:,None]-x[None,:])**2)/2
        assert abs(d1-d2)<1e-10
        diag_checks+=1
print(json.dumps({'energy_duality_comparison_checks':energy_checks,'bistochastic_dirichlet_checks':diag_checks,
 'scope':'finite operator energy and Dirichlet identities only'},sort_keys=True,indent=2))
