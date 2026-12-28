#!/usr/bin/env python3
"""Finite constituent checks: nonzero-charge torus weights, robust Weyl-design coefficient Cauchy, multiplicity bound and conditional segment factorization.
Not a simulation of the native asymptotic affine quantum gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,permutations
from collections import Counter
import math,json,random
import numpy as np

def weights():
    ncases=0;minsize=10**9
    for n in range(2,8):
        for p,q in ((1,0),(0,1),(2,0),(1,2),(3,1),(2,3)):
            if not (0<abs(p-q)<n):continue
            for tape in product(range(n),repeat=p+q):
                w=[0]*n
                for i in tape[:p]:w[i]+=1
                for i in tape[p:]:w[i]-=1
                assert sum(w)==p-q and len(set(w))>1
                counts=Counter(w);orbit=math.factorial(n)//math.prod(math.factorial(k) for k in counts.values());assert orbit>=n;minsize=min(minsize,orbit);ncases+=1
    return ncases,minsize

def haar_coeffs():
    rng=np.random.default_rng(411);ct=mult=0;worst=0.
    for n in (3,5,7,9,13,17):
        Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));S=np.roll(np.eye(n,dtype=complex),1,axis=0);Ws=np.array([np.linalg.matrix_power(S,a)@np.linalg.matrix_power(Z,b) for a,b in product(range(n),repeat=2)])
        for _ in range(80):
            x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x);y=rng.normal(size=n)+1j*rng.normal(size=n);y/=np.linalg.norm(y);coeff=np.einsum('i,kij,j->k',y.conj(),Ws,x)
            assert abs(np.mean(abs(coeff)**2)-1/n)<1e-12
            # Pointwise phase maximizing this coefficient and arbitrary phases both obey the same bound.
            mask=np.exp(-1j*np.angle(coeff));assert abs(np.mean(mask*coeff))<=n**-.5+1e-12
            phase=np.exp(2j*np.pi*rng.random(n*n));B=np.einsum('k,kij->ij',phase,Ws)/(n*n);norm=np.linalg.norm(B,2);assert norm<=n**-.5+1e-12;worst=max(worst,norm*math.sqrt(n));ct+=1
            # Artificial multiplicity matrices test the elementary HS budget, not Haar sampling.
            m=int(rng.integers(1,8));X=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m));Y=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m));X/=np.linalg.norm(X);Y/=np.linalg.norm(Y);assert np.linalg.norm(X@Y.conj().T)<=1+1e-12;mult+=1
    return ct,mult,worst

def rep(U,p,q):
    A=np.ones((1,1),complex)
    for _ in range(p):A=np.kron(A,U)
    for _ in range(q):A=np.kron(A,U.conj())
    return A

def gauge(a,b,n):return ((3*a[0]+4*a[1])%n,(2*a[0]+3*a[1]+b)%n)
def unitary(n,rng):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(X);D=np.diag(R);return Q*(D/abs(D)).conj()
def fibers(a,l,n):
    d={}
    for b in product(range(n),repeat=l):
        h=a
        for beta in b:h=gauge(h,beta,n)
        d.setdefault(h,[]).append(b)
    return d

def block(n,Q,Z,b,p,q,as_,bs_):
    U=np.eye(n,dtype=complex)
    for beta in b:U=np.linalg.matrix_power(Z,beta)@Q@U
    alpha=sum((j+1)*v*v for j,v in enumerate(b))+as_[0]*bs_[1]+as_[1]
    return np.exp(2j*np.pi*alpha/n)*rep(U,p,q)

def segments():
    rng=np.random.default_rng(731);ct=words=0;err=0.
    for n in (3,5,9):
        for p,q in ((1,0),(0,1),(2,1)) if n<=5 else ((1,0),):
            Q=unitary(n,rng);Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));l=3
            for _ in range(8):
                a=tuple(int(x) for x in rng.integers(0,n,size=2));b=tuple(int(x) for x in rng.integers(0,n,size=2));c=tuple(int(x) for x in rng.integers(0,n,size=2));F=fibers(a,l,n);G=fibers(b,l,n);assert len(F)==len(G)==n*n and all(len(v)==n**(l-2) for v in F.values()) and all(len(v)==n**(l-2) for v in G.values())
                X=[block(n,Q,Z,x,p,q,a,b) for x in F[b]];Y=[block(n,Q,Z,y,p,q,b,c) for y in G[c]];direct=np.mean([v@u for u in X for v in Y],axis=0);factor=np.mean(Y,axis=0)@np.mean(X,axis=0);e=np.linalg.norm(direct-factor);assert e<=1e-10;err=max(err,e);ct+=1;words+=len(X)*len(Y)
    return ct,words,err

def floors():
    rng=random.Random(822);ct=0
    for _ in range(1000):
        L=rng.randrange(1,100);ls=[rng.randrange(2,1000) for z in range(rng.randrange(1,30))];d=sum(ls);M=sum(x//L for x in ls);assert d<=(M+len(ls))*L;ct+=1
    return ct
if __name__=='__main__':
    a,b=weights();c,d,e=haar_coeffs();f,g,h=segments();i=floors();print(json.dumps({'nonzero_charge_weight_cases':a,'minimum_orbit_size':b,'phase_robust_exact_weyl_design_cases':c,'multiplicity_HS_cases':d,'max_scaled_weighted_norm':e,'conditional_segment_factorizations':f,'enumerated_mark_pairs':g,'max_factor_defect':h,'segment_count_cases':i,'status':'PASS'},sort_keys=True));print('PASS: narrow finite representation and conditioning controls only; no native asymptotic simulation.')
