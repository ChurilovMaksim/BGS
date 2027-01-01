#!/usr/bin/env python3
"""Finite controls for root-averaged count coupling and rank-one metric."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np,json
rng=np.random.default_rng(20270101)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z)
    d=np.diag(r); return q*(d/abs(d))
def R(v,p):
    return np.eye(len(v))+(np.exp(1j*p)-1)*np.outer(v,v.conj())
def eig(x):
    return np.angle(np.linalg.eigvals(x))%(2*np.pi)
def exact_root_mismatch(U,V,intervals):
    a,b=eig(U),eig(V); P=2*np.pi
    # Interval on angle circle [left,right) after common rotation, length<P.
    cuts=[0.,P]
    for l,h in intervals:
        for x in (a,b):
            cuts.extend((x-l)%P); cuts.extend((x-h)%P)
    c=np.array(sorted(set(cuts))); w=np.diff(c); z=(c[:-1]+c[1:])/2
    flag=np.zeros(len(z),bool)
    for l,h in intervals:
        A=((a[None,:]-z[:,None]-l)%P < h-l).sum(axis=1)
        B=((b[None,:]-z[:,None]-l)%P < h-l).sum(axis=1)
        flag|=(A!=B)
    return sum(w[flag])/P
checks=0; maxmetric=0.; maxcouple=0.; maxgs=0.
for n in [3,5,9,17,31]:
    for r in [1,min(3,n),min(5,n)]:
        for mode in [0,1,2]:
            for it in range(5):
                U=haar(n) if mode==0 else np.eye(n,dtype=complex) if mode==1 else np.diag(np.exp(2j*np.pi*np.arange(n)/n))
                V=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r));V/=np.linalg.norm(V,axis=0)
                E=np.zeros_like(V); phases=rng.uniform(-np.pi,np.pi,r)
                a=U.copy();b=U.copy();bound=0.
                for j in range(r):
                    z=V[:,j]; y=z-E[:,:j]@(E[:,:j].conj().T@z); y/=np.linalg.norm(y);E[:,j]=y
                    error=np.linalg.norm(y-z); lost=np.sum(abs(E[:,:j].conj().T@z)**2)
                    assert error**2 <= 2*lost+2e-13
                    if lost>1e-14:maxgs=max(maxgs,error**2/(2*lost))
                    Ru,Rv=R(y,phases[j]),R(z,phases[j])
                    rel=np.linalg.svd(Ru-Rv,compute_uv=False).sum()
                    assert rel<=4*error+2e-12
                    a=Rv@a;b=Ru@b;bound+=4*error
                    checks+=2
                B=E@np.diag(np.exp(1j*phases)-1)@E.conj().T
                assert np.linalg.norm(b-(np.eye(n)+B)@U)<2e-12
                intervals=[(-.3/n,1.3/n),(0,3.8/n)]
                m=exact_root_mismatch(a,b,intervals)
                trace=np.linalg.svd(a-b,compute_uv=False).sum()
                assert 2*m <= len(intervals)*trace+2e-11
                assert 2*m<=len(intervals)*bound+2e-11
                if trace>1e-12:maxmetric=max(maxmetric,2*m/(len(intervals)*trace))
                if bound>1e-12:maxcouple=max(maxcouple,2*m/(len(intervals)*bound))
                checks+=3
print(json.dumps(dict(status='PASS',checks=checks,max_metric_ratio=maxmetric,max_coupling_ratio=maxcouple,max_gram_schmidt_ratio=maxgs),sort_keys=True))
