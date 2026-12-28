#!/usr/bin/env python3
"""Independent finite tests for the TRACE-2033 small-ball and signed filter.
Not a proof of native asymptotic noncrowding or reconstruction."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import json
import numpy as np


def fourth_moments():
    roots=np.array([1,1j,-1,-1j])
    cases=0
    for n in range(1,7):
        X=roots[np.array(list(product(range(4),repeat=n)))]
        for k in range(3):
            p=np.arange(1,n+1)
            u=p**k*np.exp(.37j*(p*p+k*p));u=u/np.linalg.norm(u)
            v=X@u.conj()
            assert abs(np.abs(v).dot(np.abs(v))/len(v)-1)<2e-13
            assert abs(np.mean(abs(v)**4)-(2-np.sum(abs(u)**4)))<1e-13
            xx=np.real(v)
            assert np.mean(xx**2)>.49 and np.mean(abs(xx)>=.25)>.01
            cases+=1
    return cases


def shell_counts():
    rng=np.random.default_rng(1083001)
    n=37;r=21;D=2.2;d=.08;eta=.012;l=int(np.ceil(4*n/D));s=5
    x=np.arange(n,dtype=float);x[:6]=[0.,0.,.0004,.077,1.3,1.3]
    _,phys=np.linalg.eigh((lambda z:z+z.conj().T)(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))))
    a=(1j)**rng.integers(0,4,(n,r))
    w=(phys.conj().T@a)/np.sqrt(r)
    geo=np.ones(l)/l
    c=np.convolve(geo,geo[::-1])
    ker=np.ones(1)
    for _ in range(s):ker=np.convolve(ker,c)
    coeff=np.convolve(ker,n*n*np.array([.5,-np.cos(2*np.pi*d/n),.5]))
    deg=(len(coeff)-1)//2;m=np.arange(-deg,deg+1)
    assert abs(np.sum(ker)-1)<1.e-13 and np.sum(abs(coeff))<=2*n*n+1.e-12
    markers=np.exp(2j*np.pi*m[:,None]*x/n)
    # Work in the deliberately rotated true eigenbasis, not the physical
    # coordinates in which the independent four-phase vectors are prepared.
    G=np.einsum('ir,mi,ic->mrc',w.conj(),markers,w,optimize=True)
    locs=np.r_[rng.uniform(0,n,40),0.,.0004,x,x+d-eta/2,x-d+eta/2]
    cases=0;least=1.;worst=0.
    for y in locs:
        z=(x-y+n/2)%n-n/2;inds=np.abs(z)<=D
        if not np.any(inds):continue
        gram=w[inds]@w[inds].conj().T
        least=min(least,float(np.linalg.eigvalsh(gram)[0]))
        b=np.arange(l)
        K=np.abs(np.mean(np.exp(2j*np.pi*np.outer(z,b)/n),axis=1))**(2*s)
        F=-2*n**2*np.sin(np.pi*(z+d)/n)*np.sin(np.pi*(z-d)/n)*K
        B=w.conj().T@(F[:,None]*w)
        H=np.einsum('m,mrc->rc',coeff*np.exp(-2j*np.pi*m*y/n),G,optimize=True)
        e=float(np.linalg.norm(H-B,2));worst=max(e,worst)
        assert np.linalg.norm(H-B,2)<1.e-10
        h=int(np.count_nonzero(np.linalg.eigvalsh((H+H.conj().T)/2)>1.e-7))
        assert np.count_nonzero(abs(z)<d-eta)<=h<=np.count_nonzero(abs(z)<d+1.e-13)
        cases+=1
    assert least>.01
    # Duplicating one legitimate column destroys the one-sided local
    # frame at an actual repeated eigenvalue regardless of scale.
    repeated=np.repeat(w[[0,1],:1],r,axis=1)
    assert np.linalg.matrix_rank(repeated)==1
    return cases,least,worst


if __name__=='__main__':
    c,q,e=shell_counts()
    print(json.dumps({'four_phase_exact_enumeration':fourth_moments(),
        'signed_filter_centers':c,'min_cluster_gram':q,'max_assembly_error':e},sort_keys=True))
