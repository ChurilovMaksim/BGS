"""Finite verifiers for the centered-reader, scalar-variance and recorded-trajectory reductions.
Synthetic finite-dimensional/quantum controls; no simulation of unmeasured BGS.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError('this verification requires assertions enabled')
import itertools
import json
from collections import Counter
import numpy as np

R=np.random.default_rng(411195)
C=Counter(); epsmax=0.0

def adj(a): return a.conj().T

def unit(n):
    q,r=np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))
    return q*(np.diag(r)/np.abs(np.diag(r)))[None,:]

def univec(n):
    v=R.normal(size=n)+1j*R.normal(size=n); return v/np.linalg.norm(v)

def hfun(a,f):
    e,v=np.linalg.eigh((a+adj(a))/2); return (v*f(e))@adj(v)

def cut(a,t): return hfun(a,lambda v:(v>=t).astype(float))

def tr(a):return float(np.trace(a).real)

def sq(x): return float(np.vdot(x,x).real)

def var(r,y):
    mean=tr(r@y); z=y-mean*np.eye(len(y)); return tr(r@z@z)

def close(a,b,tol=4e-11):
    global epsmax
    v=float(abs(a-b)); epsmax=max(epsmax,v); assert v<tol, (a,b,v)

# Enumerate the broad law and every tuple (not Monte Carlo) in each reader identity.
for repeat in range(18):
    d=2+repeat%4; b=2+(repeat//2)%2; n=2+repeat%2; m=3; I,J=np.eye(d),np.eye(b)
    U=unit(d); rank=max(1,d//2); P=U[:,:rank]@adj(U[:,:rank]); p=rank/d
    V=unit(b); E=(V*R.uniform(.04,.96,b))@adj(V)
    hs=[unit(d) for _ in range(m)]; es=[unit(b) for _ in range(m)]; xs=[h@P@adj(h) for h in hs]; ys=[h@E@adj(h) for h in es]
    weights=R.dirichlet(np.ones(m)); A=sum(w*x for w,x in zip(weights,xs)); B=sum(w*y for w,y in zip(weights,ys))
    psi=univec(d*b); zs=np.array([(np.kron(x,J)-np.kron(I,y))@psi for x,y in zip(xs,ys)])
    mean=sum(w*z for w,z in zip(weights,zs)); variance=sum(w*sq(z-mean) for w,z in zip(weights,zs))
    exact=n*variance+n*n*sq(np.kron(A-p*I,J)@psi)
    est=0.; u=unit(d); X=[adj(u)@x@u for x in xs]; eta=univec(d); r=np.outer(eta,eta.conj()); meanX=sum(w*x for w,x in zip(weights,X)); EV=0.
    assert np.linalg.norm(ys[0]@ys[1]-ys[1]@ys[0])>1e-10
    for ids in itertools.product(range(m),repeat=n):
        W=np.prod(weights[list(ids)]); S=sum(xs[i] for i in ids); T=n*p*J+sum(ys[i]-B for i in ids); F=np.kron(S,J)-np.kron(I,T)
        z2=sq(F@psi); est+=W*z2; Sk=sum(X[i] for i in ids); EV+=W*var(r,Sk)
        for t,ww in [(.14,.125),(.43,.33),(1.05,.20)]:
            Q,G=cut(S,t),cut(T,t); boundary=hfun(S,lambda v:(abs(v-t)<=ww).astype(float)); bound=sq(np.kron(boundary,J)@psi)+z2/ww**2
            err=float(np.vdot(psi,(np.kron(Q,J-G)+np.kron(I-Q,G))@psi).real)
            assert err<=bound+1e-10; C['commuting_reader_threshold_comparisons']+=1
            ramp=hfun(Sk,lambda v:np.clip((v-t+ww)/(2*ww),0,1)); assert var(r,ramp)<=var(r,Sk)/(4*ww**2)+1e-10
            C['state_weighted_lipschitz_variances']+=1
        C['fully_enumerated_noncommuting_reader_tuples']+=1
    close(est,exact); close(EV,n*sum(w*var(r,x) for w,x in zip(weights,X))+n*(n-1)*var(r,meanX))
    C['nonuniform_design_center_identities']+=1

# Adaptive qubit PVM projectors from three Pauli axes. After recording a sign,
# the conditional Bloch direction is the signed axis (past-dependent labelling).
# No restricted quantum measurement calculation is used in the delayed Bell check:
# conditional states of B for fixed first sign are identical, and opposite signs orthogonal.
axes=np.eye(3)
for v in [np.array([.2,-.4,.1]),np.array([1.,2.,-1.])/np.sqrt(6),np.zeros(3)]:
    for _ in range(9):
        q=np.linalg.qr(R.normal(size=(3,3)))[0]; rv=q@v; a=(1+rv@axes)/2
        close(float(np.mean(a*(1-a))),(1-np.dot(v,v)/3)/4); C['all_input_octahedral_shot_noise_controls']+=1
    for L in range(1,7):
        col=guess=0.; bellguess=0.; pure=abs(v@v-1)<1e-10
        for w in itertools.product(range(3),repeat=L):
            paths=[(v,1.,0)]
            for i,wi in enumerate(w):
                nxt=[]
                for r,prob,secret in paths:
                    axis=axes[(wi+secret+sum(w[:i]))%3]*(-1 if (secret.bit_count()+i)%2 else 1)
                    a=(1+float(r@axis))/2
                    nxt.extend(((axis,prob*a,secret*2+1),(-axis,prob*(1-a),secret*2)))
                paths=nxt
            ps=np.zeros(2**L)
            for r,prob,code in paths: ps[code]=prob
            close(ps.sum(),1.); col+=float(ps@ps); guess+=float(max(ps))
            if np.linalg.norm(v)==0:
                bellguess+=float(max(ps[:2**(L-1)])+max(ps[2**(L-1):])); C['delayed_Bell_decoder_public_tapes']+=1
            C['adaptive_complete_public_tapes']+=1
        col/=3**L; guess/=3**L; close(col,(.5+(v@v)/6)*(2/3)**(L-1)); assert guess<=np.sqrt(col)+1e-11
        if np.linalg.norm(v)==0:
            bellguess/=3**L; assert guess-1e-11<=bellguess<=min(1.,np.sqrt(2*col))+1e-11
            if L==1: close(bellguess,1.)
        C['exact_adaptive_replica_collision_formulas']+=1

# Positive-order controls: no free pinching. Distinct signs and complex phases.
for d in range(2,8):
    I=np.eye(d); bp=np.eye(d*d); om=np.eye(d).reshape(-1)/np.sqrt(d); bell=np.outer(om,om.conj())
    for rep in range(16):
        h=unit(d); rank=1+rep%(d-1); P=h[:,:rank]@adj(h[:,:rank]); k0=np.kron(P,P.T); k1=np.kron(I-P,I-P.T)
        assert np.linalg.norm((k0+k1)@om-om)<2e-13
        u=unit(d); assert np.linalg.norm(np.kron(u,u.conj())@om-om)<2e-13
        record=k0@bell@adj(k0)+k1@bell@adj(k1); coh=(k0+k1)@bell@adj(k0+k1)
        close(tr(coh@bell),1.); close(tr(record@bell),(rank/d)**2+(1-rank/d)**2)
        lam=R.random(); partial=(1-lam)*record+lam*coh
        assert np.min(np.linalg.eigvalsh((1+lam)*record-partial))>-1e-11; C['coherent_Bell_and_partial_readout_comparisons']+=1
        psi=univec(d*d); density=np.outer(psi,psi.conj()); tensor=density.reshape(d,d,d,d); pinched=np.zeros_like(tensor)
        for i in range(d): pinched[i,:,i,:]=tensor[i,:,i,:]
        eig=np.linalg.eigvalsh(d*pinched.reshape(d*d,d*d)-density); assert min(eig)>-2e-12
        lam2=R.dirichlet(np.ones(d)); amp=np.sqrt(lam2); dominant=np.diag(amp*amp.sum())-np.outer(amp,amp); assert min(np.linalg.eigvalsh(dominant))>-2e-12
        bad=(d-.1)*np.diag(np.full(d,1/d))-np.ones((d,d))/d; assert min(np.linalg.eigvalsh(bad))<-.05/d
        C['separable_dominance_and_sharp_Schmidt_fixtures']+=1
# Exact monomial one-design alone is a negative control for (5).
for d in range(2,12):
    for a in range(d):
        for b in range(d):
            unitary=np.roll(np.diag(np.exp(2j*np.pi*b*np.arange(d)/d)),a,axis=0); ps=abs((unitary@np.eye(d)[:,0])[0])**2
            assert ps*(1-ps)<1e-13; C['one_design_only_deterministic_computational_controls']+=1
print(json.dumps({'counts':dict(sorted(C.items())),'max_equality_error':epsmax,'scope':'finite algebra and measured synthetic comparison, not unmeasured BGS'},sort_keys=True,indent=2))
