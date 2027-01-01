#!/usr/bin/env python3
"""Independent checks of finite components of the two named analytic sources.
No sampling a native conditional premise.  Python -O/-OO intentionally refused.
"""
if not __debug__: raise RuntimeError('optimized Python unsupported')
import itertools, math, json, os
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(41331); count=Counter(); worst={}
def ck(name,val):
    if not val: raise ValueError(name)
    count[name]+=1
def ff(A,k):
    v=np.maximum(np.linalg.eigvalsh((A+A.conj().T)/2),0)
    return math.factorial(k)*sum(np.prod(z) for z in itertools.combinations(v,k))
# Direct finite repeated rank–r occupation costs, not the written closed formula.
for L in range(1,11):
    a=lambda j:F(j*j,L*L)
    for r in range(L+1):
        shortest=sum((a(L+j)-a(L-1-j) for j in range(r)),F(0))
        ck('integer_neumann_shell_cost',shortest==F(2*L-1,L*L)*r*r)
        if r<L:
            for i in range(17):
                t=F(i,17); s=r+t; cost=shortest+t*(a(L+r)-a(L-1-r))
                ck('fractional_neumann_shell',cost>=F(2*L-1,L*L)*s*s)
# Position and derivative Gram matrices, including off-diagonal coherence between two Fermi sectors.
q,w=leggauss(56)
for L in (3,4,5,8,11):
    D=2*L+3; j=np.arange(D); km=np.pi*j/L; norm=np.sqrt(np.where(j,2,1)/L); H=km**2
    for rep in range(8):
        O=np.linalg.qr(rng.normal(size=(D,L))+1j*rng.normal(size=(D,L)))[0]
        if rep==0: O=np.eye(D,L)
        A=O.copy(); A[L:]=0; E=O-A; gram=O@O.conj().T; r=np.sum(np.diag(gram)[L:].real)
        energy=np.sum(np.diag(gram).real*H); base=H[:L].sum(); eq=(np.diag(gram).real*H)[L:].sum()
        ck('coherent_kinetic_tail',eq<=energy-base+np.pi**2*r+1e-10)
        for ell in (.37,1.,1.4):
            origins=(0., .17*(L-ell), .67*(L-ell),L-ell)
            for x0 in origins:
                x=x0+(q+1)*ell/2; mode=np.cos(np.outer(x,km))*norm; der=-np.sin(np.outer(x,km))*km*norm
                G=(mode.T*(w*ell/2))@mode; Dg=(der.T*(w*ell/2))@der
                ck('neumann_local_pauli_kernel',np.max(np.sum(mode[:,:L]**2,axis=1))<=2+1e-12)
                Gm=[Y.conj().T@G@Y for Y in (O,A,E)]
                ext=[0]+[ff(Gm[2],i) for i in (1,2,3)]; extkin=np.trace(E.conj().T@Dg@E).real
                ck('local_fermion_third_kinetic',(2*ext[3]+3*ext[2])*np.pi**2/(6*ell**2)<=extkin+1e-9)
                for i in (1,2,3):
                    delta=abs(math.sqrt(ff(Gm[0],i))-math.sqrt(ff(Gm[1],i)))
                    bound=sum(math.comb(i,l)*(2*ell)**((i-l)/2)*math.sqrt(ext[l]) for l in range(1,i+1))
                    ck('mixed_particle_hole_amplitude',delta<=bound+2e-8)
# Test the independent block-success implication and its disjoint provenance ledger for real as well as integer q.
for _ in range(1250):
    bnum=int(rng.integers(1,14)); jnum=int(rng.integers(1,30)); C=rng.integers(0,14,(bnum,jnum)); tot=C.sum(axis=0)
    r=C.sum(axis=1); R=int(rng.integers(1,max(2,int(max(r))+1))); K=int(rng.integers(2,9)); b=1/(4*K)
    good=r>=R
    for p in (1,1.3,2,3):
        subsum=(C**p*(C>=b*np.sqrt(r)[:,None])*good[:,None]).sum(axis=0)
        ck('disjoint_provenance',np.all(subsum<=tot**p*(tot>=b*math.sqrt(R))+1e-8))
        for hits,n in zip(C[good],r[good]):
            J=min(len(hits),math.floor(K*math.sqrt(n)))
            if sum(sorted(hits,reverse=True)[:J])>=n/2:
                ck('whole_bin_threshold',np.sum(hits**p*(hits>=b*math.sqrt(n)))+1e-8 >= (b*math.sqrt(n))**(p-1)*n/4)
# Random deterministic ordered arcs: external cotangent attraction cannot increase centered within-block spread.
for N in range(4,28):
    for _ in range(14):
        x=np.sort(rng.uniform(0,N,N)); start=int(rng.integers(0,N)); k=int(rng.integers(2,N))
        x=np.r_[x[start:],x[:start]+N]; B=x[:k]; out=x[k:]; drift=0.
        for i in range(k):
            d=B[i]-np.delete(B,i); drift+=np.sum(d*(np.pi/N)/np.tan(np.pi*d/N))
        ck('internal_pair_drift',drift<=k*(k-1)+1e-8)
        for y in out:
            attr=np.dot(B-B.mean(),(np.pi/N)/np.tan(np.pi*(B-y)/N)); ck('single_outside_attraction',attr<1e-8)
# Direct canonical identity on arbitrary common-root clustered spectra; show it includes diagonal and wrapping.
for N in (7,11,17,29,53,71):
    m=np.arange(0,2*N+1); weight=16*np.maximum(0,1-4*np.abs(m/N-1.5))**2
    for rep in range(12):
        if rep%3==0: x=(rng.integers(0,N//2,N)+.001*rng.normal(size=N))%N
        elif rep%3==1: x=(N/2+.24*rng.normal(size=N))%N
        else: x=rng.uniform(0,N,N)
        dist=(x[:,None]-x[None,:]+N/2)%N-N/2; W=np.exp(2j*np.pi*dist[:,:,None]*m/N)@(weight/N)
        ed=np.sum(weight*abs(np.exp(2j*np.pi*x[:,None]*m/N).sum(axis=0))**2)/N**2
        ck('direct_canonical_full_pair',abs(W.sum()/N-ed)<2e-9)
        ck('canonical_ring_envelope',np.max((1+dist*dist)*abs(W))<64+1e-7)
        shift=rng.uniform(); bins=np.floor((x-shift)%N).astype(int); occ=np.bincount(bins,minlength=N)
        ib=(bins[:,None]-bins[None,:]+N//2)%N-N//2
        for K in (1,2,5):
            for cut in (1,2,3):
                keeps=(np.maximum(occ[bins][:,None],occ[bins])<=K)&(abs(dist)<=cut)
                near=256/N*np.sum((np.maximum(occ[bins][:,None],occ[bins])>K)/(1+ib*ib)); far=256/N*np.sum((abs(ib)>cut-1)/(1+ib*ib))
                ck('two_cutoff_pair_tail',abs(ed-W[keeps].sum()/N)<=near+far+1e-7)
print(json.dumps({'status':'PASS','checks':dict(count)},sort_keys=True, indent=2))
