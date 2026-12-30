#!/usr/bin/env python3
"""Finite numerical replay of the exact deterministic block algebra, Hardy marks,
and terminal pointwise crossing inequality. Not an asymptotic/native proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
import json, math
rng=np.random.default_rng(20261230)
TWOPI=2*np.pi

def step(B, v, al, z, xs, N):
    A=al*B
    # all lifts exact, independently of numerical branch wrapping
    vn=v+xs[:,None]/N-2*np.imag(np.log(1-A[None,:]*np.exp(1j*v))-np.log(1-A)[None,:])
    Bn=z*(B-np.conj(al))/(1-al*B)
    return Bn,vn,A

def block_report(N,L,amp,M):
    theta=TWOPI*np.arange(M)/M; z=np.exp(1j*theta)
    xs=np.array([.7,4.7,12.3]); al=amp*np.exp(1j*rng.uniform(0,TWOPI,size=N-1))*rng.uniform(.2,1,size=N-1)
    B=z.copy();v=np.broadcast_to(xs[:,None]/N,(len(xs),M)).copy()
    cap=0.; erre=0.; hardy=0.; marked_ratio=0.;unmarked=0.; meanerr=0.; cases=0
    for b in range(0,int(.8*N),L):
        bl=al[b:min(b+L,int(.8*N))]; l=len(bl)
        vb=v.copy(); As=[]
        for a in bl:
            B,v,A=step(B,v,a,z,xs,N);As.append(A)
        As=np.array(As);Z=As.sum(0);W=(As**2).sum(0);Q=np.sum(abs(bl)**2)
        D=(Z**2-W)/2
        E=np.zeros(M,dtype=complex); direct=np.zeros_like(v)
        for j in range(l):
            for h in range(j):
                E+=As[j]*np.conj(As[h]); direct+=4*np.real(np.exp(1j*vb)*As[j])*np.imag((np.exp(1j*vb)-1)*As[h])
        I=np.imag(E);E2=(abs(Z)**2-Q)/2+1j*I
        H=np.imag((np.exp(2j*vb)-1)*W)+2*np.imag(np.exp(1j*vb)*(np.exp(1j*vb)-1)*D+np.exp(-1j*vb)*(np.exp(1j*vb)-1)*np.conj(E2))
        expected=np.imag((np.exp(2j*vb)-1)*W)+direct
        erre=max(erre,float(np.max(abs(H-expected))),float(np.max(abs(E-E2))))
        residual=v-vb-l*xs[:,None]/N-2*np.imag((np.exp(1j*vb)-1)*Z)-H
        amax=max(abs(bl));bound=(l*amax)**3+l*amax*l/N
        cap=max(cap,float(np.max(abs(residual)))/bound)
        mark=np.exp(1j*(vb[0]+vb[1]))
        mres=abs(np.mean(mark*Z**2))+abs(np.mean(mark*W))
        marked_ratio=max(marked_ratio,mres/(amax**3*l**3))
        hardy=max(hardy,abs(np.mean(Z)),abs(np.mean(W)),abs(np.mean(Z**2)))
        unmarked=max(unmarked,(abs(np.mean(abs(Z)**2)-Q)+abs(np.mean(I)))/(amax**3*l**3))
        meanerr=max(meanerr,float(np.max(abs(np.mean(v,axis=1)-(b+l+1)*xs/N))))
        cases+=1
    if not (erre<1.e-10 and cap<30 and hardy<1e-8 and marked_ratio<10 and unmarked<10 and meanerr<1e-7):
        raise RuntimeError('original finite predicate failed at line 46')
    return dict(N=N,L=L,amp=amp,mesh=M,blocks=cases,quad_identity_max=erre,block_remainder_scaled_max=cap,unmarked_Hardy_max=float(hardy),marked_square_scaled_max=float(marked_ratio),unmarked_variance_area_scaled_max=float(unmarked),mean_lift_maxerr=meanerr)

def terminal_report(N,M):
    theta=TWOPI*np.arange(M)/M;z=np.exp(1j*theta)
    xs=np.array([.7,4.7,12.3,25.]); al=.28*np.exp(1j*rng.uniform(0,TWOPI,size=N-1))*rng.uniform(.25,1,size=N-1)
    B=z.copy();v=np.broadcast_to(xs[:,None]/N,(len(xs),M)).copy(); floors=[np.floor(v/TWOPI).astype(int)]
    for a in al:
        B,v,A=step(B,v,a,z,xs,N);floors.append(np.floor(v/TWOPI).astype(int))
    if not (np.min(np.diff(np.array(floors),axis=0))>=0):
        raise RuntimeError('original finite predicate failed at line 55')
    level=np.exp(1j*.731);start=np.mod(np.angle(B/level),TWOPI)/TWOPI
    Y=v/TWOPI; C=np.floor(start+Y).astype(int)
    points=0; slack=1e9
    for k in [0,N//3,2*N//3,N-1]:
        Mk=floors[k];gap=Y-Mk
        if not (np.min(gap)>=-1e-12):
            raise RuntimeError('original finite predicate failed at line 61')
        for eta in [.03,.1,.3,.7]:
            direct=(C!=Mk)
            bound=(gap>eta)|(start>=1-eta)
            if not (not np.any(direct&~bound)):
                raise RuntimeError('original finite predicate failed at line 65')
            rhs=np.mean(start>=1-eta)+np.mean(gap,axis=1)/eta
            slack=min(slack,float(np.min(rhs-np.mean(direct,axis=1))))
            points+=len(xs)*M
    meanerr=float(np.max(abs(np.mean(Y,axis=1)-xs/TWOPI)))
    if not (meanerr<1e-6 and slack>=-1e-12):
        raise RuntimeError('original finite predicate failed at line 70')
    return dict(N=N,mesh=M,pointwise_cases=points,min_integrated_bound_slack=slack,terminal_lift_mean_maxerr=meanerr)

report={'scope':'synthetic fixed coefficients: finite algebra/phase checks only; no native inference', 'blocks':[block_report(N,L,.5/np.sqrt(N),16384) for N,L in [(127,4),(511,6),(1023,8)]], 'terminal':[terminal_report(N,32768) for N in [11,31,71]]}
print(json.dumps(report,indent=2))
