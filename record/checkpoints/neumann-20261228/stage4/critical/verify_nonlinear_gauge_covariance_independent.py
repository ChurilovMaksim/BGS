#!/usr/bin/env python3
"""Independent finite quantitative checks of arbitrary-V diagonal mixed covariance.
Seeded comparator unitaries only; the fixed-native gap is a separately reviewed premise.
"""
import sys
if not __debug__:raise SystemExit('optimized mode refused')
import itertools as it
import numpy as np
import scipy.linalg as la

def need(c,m):
    if not c:raise RuntimeError(m)
def randU(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return la.qr(a)[0]
def hs(a):return la.norm(a,'fro')/np.sqrt(a.shape[0])

if __name__=='__main__':
    rng=np.random.default_rng(1282026);pairs=0;evals=0;exact=0;worst=0.;gauge=0
    for n in (3,5,7,9,13):
        U=randU(n,rng);mean=np.ones((n,n))/n;theta=la.norm(abs(U)**2-mean,2);q=1-(1-theta)/36
        for k in range(12):
            if k%4==0:V=np.diag(np.exp(1j*rng.uniform(0,6,n)))
            elif k%4==1:V=randU(n,rng)
            elif k%4==2:
                x=rng.normal(size=n)+1j*rng.normal(size=n);x/=la.norm(x);V=U@(np.eye(n)-2*np.outer(x,x.conj()))
            else:
                H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2;V=U@la.expm(1j*.01*H)
            B=U*V.conj();sv=la.svdvals(B);need(sv[1]<=q+1e-12,'second singular gap');e,W=la.eig(B)
            need(np.sort(abs(e))[-2]<=np.sqrt(q)+1e-12,'second eigenvalue gap')
            for i,lam in enumerate(e):
                if abs(lam)<1e-14:continue
                x=W[:,i]*np.sqrt(n)/la.norm(W[:,i]);E=np.diag(np.exp(1j*np.angle(x)));z=lam/abs(lam)
                d=hs(U@E-z*E@V);bound=(4/np.sqrt(1-theta)+np.sqrt(2))*np.sqrt(max(0,1-abs(lam)))
                need(d<=bound+2e-10,'actual extracted diagonal-phase gauge upper bound');evals+=1
            pairs+=1
            edge=np.diag(np.exp(1j*rng.uniform(0,6,n)));phase=np.exp(1.7j);w=phase*edge@U@edge.conj().T;T=U*w.conj();ev=la.eigvals(T)
            need(np.min(abs(ev-phase.conjugate()))<1e-10,'exact diagonal gauge slow eigenvalue');gauge+=1
            if n==3:
                Z=np.exp(2j*np.pi*np.arange(n)/n)
                for m in (1,2,3):
                    val=0j
                    for seq in it.product(range(n),repeat=m):
                        A=np.eye(n,dtype=complex);D=A.copy()
                        for b in seq:A=np.diag(Z**b)@U@A;D=np.diag(Z**b)@V@D
                        val+=np.trace(A)*np.trace(D).conj()/n**m
                    err=abs(val-np.trace(np.linalg.matrix_power(B,m)));worst=max(worst,err);need(err<1e-10,'mixed mark trace compression');exact+=1
    print(f'PASS {pairs} arbitrary-unitary singular-gap cases, {evals} explicit extracted gauges, {gauge} exact gauge eigenvalues, {exact} direct common-mark checks; maximum trace residual={worst:.3g}')
