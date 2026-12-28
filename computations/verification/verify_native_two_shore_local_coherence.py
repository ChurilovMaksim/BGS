#!/usr/bin/env python3
"""Finite slice, partial-trace, dyadic cutoff and edge-cover checks; not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
import math,json,numpy as np
from collections import Counter

def need(ok,why):
    if not ok: raise ValueError(why)
def tn(x):return np.linalg.svd(x,compute_uv=False).sum()
def slc(R,labels,l,n):
    ok=np.all((labels[:,None,:]-labels[None,:,:]-l)%n==0,axis=2);return ok*R
def total(rho,labels,n):
    return {w:rho.diagonal().real[np.all(labels==w,axis=1)].sum() for w in product(range(n),repeat=2)}
def go():
    rng=np.random.default_rng(311);counts=Counter();n=3;labs=np.array(list(product(range(n),repeat=2)));d=len(labs);c=np.array([(a+b)%n for a in labs for b in labs]);D=len(c)
    x=rng.normal(size=D)+1j*rng.normal(size=D);x/=np.linalg.norm(x);pure=x[:,None]*x.conj()[None,:];y=rng.normal(size=(D,4))+1j*rng.normal(size=(D,4));mix=y@y.conj().T;mix/=mix.trace();p=total(pure,c,n)
    for rho in [pure,mix]:
        pr=(rho.reshape(d,d,d,d)).trace(axis1=1,axis2=3)
        for l in labs:
            h=slc(rho,c,l,n);part=h.reshape(d,d,d,d).trace(axis1=1,axis2=3);rhs=slc(pr,labs,l,n)
            need(np.linalg.norm(part-rhs)<2e-14 and tn(part)<=tn(h)+1e-14,'partial-trace intertwiner/contraction');counts['partial_trace_slices']+=1
            avg=np.zeros_like(rho)
            for v in labs:
                vph=np.exp(2j*np.pi*(c@v)/n);t=np.exp(-2j*np.pi*(l@v)/n);avg+=t*vph[:,None]*rho*vph.conj()[None,:]/n**2
            need(np.linalg.norm(avg-h)<2e-14,'Fourier exact slice');counts['finite_character_slices']+=1
            if rho is pure:
                overlap=sum(math.sqrt(p[w]*p[tuple((np.array(w)+l)%n)]) for w in p);need(abs(overlap-tn(h))<1e-14,'pure Hellinger');counts['pure_affinities']+=1
    # Sharp projection normalization factor and pair differences (disjoint pairs use commuting label variables).
    for _ in range(32):
        A=rng.choice(D,size=48,replace=False);P=np.zeros(D);P[A]=1.;z=P*x;prob=np.linalg.norm(z)**2;z/=np.sqrt(prob);sigma=z[:,None]*z.conj()[None,:]
        need(abs(tn(sigma-pure)-2*np.sqrt(1-prob))<2e-14,'gentle distance factor');counts['normalized_projection']+=1
        for l in labs:need(tn(slc(sigma-pure,c,l,n))<=tn(sigma-pure)+2e-14,'interference Lipschitz');counts['slice_lipschitz']+=1
        vec=rng.random((8,8,8));vec/=vec.sum()
        for a,b,c0 in product(range(1,5),repeat=3):
            v=vec[:a,:b,:c0].sum();upper=vec[0,0,0]+vec[1:a,:,:].sum()+vec[:,1:b,:].sum()+vec[:,:,1:c0].sum();need(v<=upper+1e-15,'disjoint pairing collar');counts['joint_collar_bounds']+=1
    # Moving cyclic mesh examples (seam-aware), exact local-shift exclusion and high dimension.
    for n in (33,63,105):
        for step in (3,7):
            A={(i,j) for i in range(0,n-step,step) for j in range(0,n//2,step)}
            for u,v in product(range(1-step,step),repeat=2):
                if (u,v)==(0,0):continue
                need(not any(((i+u)%n,(j+v)%n) in A for i,j in A),'residue local hole');counts['mesh_nonoverlaps']+=1
    # Radial sheet counts under uniformly bounded inverse transpose: summing same Fourier shifts before applying a_l costs O(1), not O(log N).
    for h in (8,12,16,24,32):
        for K in (2,4):
            weights={j:max(0,min(1,(j-2)/K,(h-1-j)/K)) for j in range(1,h+1)}
            hat=lambda x:max(0.,1-abs(x)); envelope=lambda x:sum(w*hat(x-j) for j,w in weights.items())
            for z in np.linspace(0,h,4*h+1):
                need(sum(any(abs(z+t-j)<1 for t in [-2.,-1.,0.,1.,2.]) for j in weights)<=7,'dyadic transported overlap')
                for t in (-1.75,-.21,.41,1.63):
                    need(abs(envelope(z+t)-envelope(z))<=abs(t)/K+1e-14,'radial ramp bound');counts['dyadic_bounds']+=1
    for n in range(1,16):
        for b in product((False,True),repeat=n):
            covered=sum(bool(i or j) for i,j in zip(b,b[1:]));need(covered<=2*sum(b),'time-domain endpoint cover');counts['date_covers']+=1
    return {'status':'PASS','checks':dict(counts),'boundary':'Exact finite Fourier/support and numerical slice, dyadic, and disjoint-collar controls only. Does not verify Hamiltonian group closure, scaled Egorov or the asymptotic pin.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
