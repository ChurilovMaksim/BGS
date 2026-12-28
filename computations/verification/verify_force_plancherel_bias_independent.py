#!/usr/bin/env python3
"""Finite independent force-square/common-mark/coset enumerator audit; not a limit proof."""
if not __debug__: raise RuntimeError('Optimized mode not allowed.')
from itertools import product
import numpy as np,math,json
from collections import Counter

def need(ok,why):
    if not ok: raise ValueError(why)
def go():
    rng=np.random.default_rng(1284); counts=Counter()
    for N,m in [(3,4),(5,3),(3,6)]:
        u,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))); D=N**m;G=np.array(list(product(range(N),repeat=m)),int);z=np.exp(2j*np.pi/N);Li=lambda x:(6*x-np.roll(x,1,axis=-1)-np.roll(x,-1,axis=-1))%N
        L=Li(G);e=G[:,np.arange(m)];f=np.prod(u[e,np.roll(e,-1,axis=1)],axis=1);sh=(N,)*m;C=np.conjugate(np.fft.ifftn(abs(np.fft.fftn(f.reshape(sh)))**2)).reshape(-1);B=np.zeros(D,complex);np.add.at(B,np.ravel_multi_index(tuple(L.T),sh),C); raw=abs(B)**2;square=raw.copy();square[0]=0.;F=(np.fft.ifftn(B.reshape(sh))*D).reshape(-1);K=G[np.all(L==0,axis=1)]
        Dm=[np.diag(z**(s*np.arange(N))) for s in range(N)];signed=lambda f:abs(np.trace(np.linalg.multi_dot([Dm[t]@u for t in f])))**2
        for v in G:need(abs(F[np.ravel_multi_index(tuple(v),sh)]-signed((-Li(v))%N))<1e-10,'force dual mark sign');counts['native_trace_word_shape']+=1
        for v in G[::max(1,D//40)]:
            value=np.sum(square*z**((G@v)%N));ip=np.ravel_multi_index(tuple(((G+v)%N).T),sh);cov=np.mean(F*F[ip]);need(abs(value-(cov-raw[0]))<2e-10,'common mark force identity');counts['two_gauge_ward']+=1
            # Test annihilator *sum*, as opposed to mistaken average, using explicit active offset cases.
            if sum(v)%3==0:
                I0=np.array([signed(g) for g in G]);Ij=np.array([signed((g-Li(v))%N) for g in G]);coeff=sum(np.mean(z**((G@h)%N)*I0*Ij) for h in K);need(abs(cov-coeff)<2e-10,'subgroup normalization');counts['kernel_inside_common_marks']+=1
        S=np.zeros((N,N,N,N),complex)
        for i,j in product(range(N),repeat=2):S[i,j,j,i]=1
        I=np.eye(N).reshape(N,N,1,1)*np.eye(N).reshape(1,1,N,N);w=S-I/N;w/=np.linalg.norm(w)
        for v in range(N):
            sign=z**(v*(np.arange(N)[:,None]-np.arange(N)[None,:]));need(abs(np.vdot(w,w*sign[None,None,:,:])-(1 if v==0 else -1/(N*N-1)))<1e-14,'traceless swap overlap');counts['traceless_swap']+=1
        for v in K[1:]:need(sum(v!=0)*2>=m,'nonzero recurrence density');counts['nonzero_recurrences']+=1
        for p in range(1,m+1):
            if m%p:continue
            v=G.reshape(-1,m//p,p);need(np.all(L.reshape(-1,m//p,p).sum(1)%N==Li(v.sum(1)%N)),'folded force image');counts['full_folded_identities']+=D
    for q in range(1,5):
        for N in [3,5,7]:
            for k in (1,3,7):
                kexp=sum(2**(k*(q-sum(x!=0 for x in t))) for t in product(range(N),repeat=q));need(kexp==(2**k+N-1)**q,'exact Fourier enumerator');counts['integer_enumerators']+=1
    return {'status':'PASS','checks':dict(counts),'boundary':'Synthetic small-dimensional numerical trace-identity tests and exact discrete enumerations. No numerical proof of a native asymptotic gap.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
