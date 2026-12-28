#!/usr/bin/env python3
"""Finite constituent controls for collective total-hop classical gap.

Literal direct stripes, weighted tangent rank near coincidence, dyadic
relative diffusion proxy, exact positive record-fold trace and swap covariance.
The uniform classical rescaled geometry and quantum delocalization are analytic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
from math import floor
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def stripes():
    support=list(product(range(-1,2),range(-9,10)))
    s1=lambda k:(3*k[0]-4*k[1],-2*k[0]+3*k[1])
    s2=lambda k:s1(s1(k))
    require({k for k in support if s1(k)[0]==-4}=={(0,1)},'unique collective position stripe')
    require(not {k for k in support if s2(k)[0]==-4},'no doubled position source')
    require({k for k in support if s1(k)[0]==7}=={(1,-1)},'unique mixed stripe')
    require({k for k in support if s1(k)[0]==3}=={(1,0)},'unique third stripe')
    w=np.array(s1((0,1)));k=np.array(s1((1,-1)));l=np.array(s1((1,0)))
    require(np.array_equal(w+k,l),'third field exact sum')
    require(np.array_equal(5*w+3*k,[1,0]) and np.array_equal(7*w+4*k,[0,1]),'exact integer basis')
    return len(support)


def weighted_rank():
    rng=np.random.default_rng(5159)
    w=np.array([-4,3]);k=np.array([7,-5]);l=w+k;v0=np.array([0,1])
    J=lambda p:np.array([-p[1],p[0]],float)
    mn=10.;cases=0;worst_phase=1.
    # Sample almost coincident pairs and macroscopic pairs. Use stable
    # divided differences expm1(...)/r for relative rescaling.
    for r in (1e-11,1e-8,1e-5,1e-3,.07,.2,.4,.5):
        dirs=rng.normal(size=(1000,2));dirs/=np.max(np.abs(dirs),axis=1)[:,None]
        for direction in dirs:
            z=rng.random(2);d=r*direction
            rows=[np.concatenate((J(v0),[0,0])),np.concatenate((J(w),[0,0]))]
            chords=[]
            for p in (w,k,l):
                phase=np.exp(2j*np.pi*np.dot(p,z))
                chord=np.expm1(2j*np.pi*np.dot(p,d))
                chords.append(abs(chord))
                row=np.concatenate((phase*J(p),phase*chord/r*J(p)))
                rows.extend((row.real,row.imag))
            chord2=sorted(chords)[-2]
            require(chord2/r>=2/11-1e-12,'two detecting independent phase chords')
            sv=float(np.linalg.svd(np.array(rows),compute_uv=False)[-1])
            require(sv>1e-3,'rescaled full rank at arbitrary near coincidence')
            mn=min(mn,sv);cases+=1;worst_phase=min(worst_phase,chord2/r)
    return {'samples':cases,'minimum_rescaled_sv':mn,'minimum_two_phase_ratio':worst_phase}


def relative_shell_proxy():
    # A finite relative-coordinate local kernel with jump radius proportional
    # to distance from coincidence. This probes the dyadic-scale mechanism
    # only; it is not the actual collective kernel of the proof.
    values=[]
    for n in (9,17,25):
        b=n//2
        pts=np.array([(i,j) for i in range(-b,b+1) for j in range(-b,b+1) if i or j])
        r=np.max(np.abs(pts),axis=1)
        delta=np.abs(pts[:,None,:]-pts[None,:,:])
        delta=np.minimum(delta,n-delta)
        dist=np.max(delta,axis=2)
        # Symmetrized local energy, with volume-normalizing inverse radius.
        radius=np.maximum(1,np.floor(r*.5)).astype(int)
        W=(dist<=radius[:,None]).astype(float)/radius[:,None]**2
        W=(W+W.T)/2;np.fill_diagonal(W,0)
        Lap=np.diag(W.sum(axis=1))-W
        ev=np.linalg.eigvalsh(Lap)
        require(ev[0]>-1e-10 and ev[1]>.005,'positive weighted relative diffusion proxy gap')
        values.append([n,float(ev[1])])
    return values


def positive_trace_and_swap():
    rng=np.random.default_rng(5160);worst=0.;cases=0
    for n in (3,5):
        dim=n*n
        offsets=(np.arange(n)[None,:]-np.arange(n)[:,None]).ravel()%n
        ps=[np.diag((offsets==c).astype(float)) for c in range(n)]
        trperm=np.array([j*n+i for i in range(n) for j in range(n)])
        for _ in range(3):
            U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            Q=np.kron(U,U.conj())
            require(np.linalg.norm(Q.conj()-Q[np.ix_(trperm,trperm)],'fro')<1e-12,'within-End transpose covariance')
            for c in range(n):
                require(np.array_equal(ps[c][np.ix_(trperm,trperm)],ps[-c%n]),'offset sign reversal')
            P=np.kron(offsets,np.ones(dim,dtype=int))+np.kron(np.ones(dim,dtype=int),offsets)
            # P_+ compressed index set, V=Q⊗Q.
            inds=np.flatnonzero(P%n==0)
            A=np.kron(Q,Q)[np.ix_(inds,inds)]
            require(len(inds)==n**3,'full total-hop range dimension')
            for d in (1,2,3):
                direct=0.
                for word in product(range(n),repeat=d):
                    B=np.eye(dim,dtype=complex)
                    for c in word:
                        B=ps[c]@Q@B
                    direct+=abs(np.trace(B))**2
                folded=np.trace(np.linalg.matrix_power(A,d))
                e=abs(direct-folded);worst=max(worst,e);cases+=1
                require(e<3e-12,'positive total-hop folded trace')
            # Physical swap commutes with collective U and Z, hence all
            # conjugate subgroup generators.
            swap=np.eye(dim)[trperm,:]
            v=np.kron(U,U);Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));d0=np.kron(Z,Z)
            require(np.linalg.norm(swap@v-v@swap,'fro')<1e-12,'collective swap invariance')
            for j in (0,1,2):
                uj=np.linalg.matrix_power(v,j);D=uj.conj().T@d0@uj
                require(np.linalg.norm(swap@D-D@swap,'fro')<1e-12,'observed group swap invariant')
    return {'trace_cases':cases,'max_abs_trace_error':worst}


if __name__=="__main__":
    print(json.dumps({'stripes':stripes(),'weighted_rank':weighted_rank(),
                      'relative_shell_proxy':relative_shell_proxy(),
                      'positive_trace_swap':positive_trace_and_swap(),'status':'PASS'},sort_keys=True))
