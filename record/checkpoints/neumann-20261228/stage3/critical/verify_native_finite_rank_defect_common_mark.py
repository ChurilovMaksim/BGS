#!/usr/bin/env python3
"""Finite independent block surgery, mixed pairing and scar tests on seeded unitary comparators.
The literal native all-degree gap and asymptotic law are analytic inputs, not simulated here.
"""
import sys
if not __debug__:
    raise SystemExit('optimized mode refused')
import itertools as it
import numpy as np
import scipy.linalg as la


def check(c,msg):
    if not c:raise RuntimeError(msg)

def random_u(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=la.qr(a);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))

def invsqrt(A):
    e,v=la.eigh(A);check(np.min(e)>0,'proper frame');return (v*(e**(-.5)))@v.conj().T

def surgery(U,s):
    n=len(U);defect=list(range(1,s+1));extended=np.array([i for i in range(n) if i not in defect]);D=U[np.ix_(defect,defect)];A=U[np.ix_(extended,extended)];B=U[np.ix_(extended,defect)];C=U[np.ix_(defect,extended)]
    F=B@invsqrt(np.eye(s)-D.conj().T@D);J=C.conj().T@invsqrt(np.eye(s)-D@D.conj().T)
    Q=A+F@(np.eye(s)+D.conj().T)@J.conj().T;V=np.zeros_like(U);V[np.ix_(defect,defect)]=np.eye(s);V[np.ix_(extended,extended)]=Q
    check(la.norm(F.conj().T@F-np.eye(s))<1e-10 and la.norm(J.conj().T@J-np.eye(s))<1e-10,'isometric flat frames')
    check(la.norm(A@J+F@D.conj().T)<1e-10,'exact A J identity')
    check(la.norm(Q.conj().T@Q-np.eye(n-s))<1e-10,'punctured unitary')
    check(abs(la.norm(U-V,'fro')**2-4*s)<1e-10,'exact squared Frobenius cost')
    check(np.count_nonzero(la.svdvals(U-V)>1e-10)<=2*s,'finite rank bound')
    check(la.norm(A@Q.conj().T-(np.eye(n-s)-F@(np.eye(s)+D.conj().T)@F.conj().T))<1e-10,'output pair identity')
    check(la.norm(A.conj().T@Q-(np.eye(n-s)-J@(np.eye(s)+D)@J.conj().T))<1e-10,'adjoint pair identity')
    aa=np.trace(A@Q.conj().T)/(n-s); predicted=1-(s+np.trace(D.conj().T))/(n-s)
    check(abs(aa-predicted)<1e-11,'exact scalar slow pair overlap')
    VQ=V.copy();VQ[np.ix_(defect,defect)]=0
    return V,VQ,extended,aa

def block(mats,I):
    B=np.ones((len(I),len(I)),complex)
    for i,A in enumerate(mats): B*=A[I[:,i,None],I[None,:,i]]
    return B

def check_pairings(U,VQ,extended,aa,s):
    n=len(U);cnt=0;worstoff=0.;worstres=0.
    for k in (1,2):
        perms=list(it.permutations(range(k)))
        for bits in it.product((0,1),repeat=2*k):
            I=np.array(list(it.product(*[extended if b else range(n) for b in bits])),dtype=int)
            I=I[(I[:,:k].sum(1)-I[:,k:].sum(1))%n==0]
            B=block([VQ if b else U for b in bits[:k]]+[(VQ if b else U).conj() for b in bits[k:]],I)
            vs=[];overlaps=[]
            for p in perms:
                x=np.all(I[:,k:]==I[:,list(p)],axis=1).astype(float);x/=la.norm(x);vs.append(x)
                pred=1+0j
                for j,i in enumerate(p):
                    if bits[i]!=bits[k+j]:pred*=aa if bits[i]==0 else aa.conjugate()
                overlaps.append(pred)
            E=np.column_stack(vs);K=E.conj().T@(B@E-E)
            check(np.max(abs(np.diag(K)-(np.array(overlaps)-1)))<1e-10,'mixed exact diagonal pairing overlap')
            off=K-np.diag(np.diag(K));worstoff=max(worstoff,n*n*np.max(abs(off)))
            worstres=max(worstres,n*la.norm(B@E-E,2),n*la.norm(B.conj().T@E-E,2))
            cnt+=1
    check(worstoff<100 and worstres<100,'fixed finite envelope for slow coupling')
    return cnt,worstoff,worstres

def scar_identity(U,V,VQ,extended,s):
    n=len(U);Z=np.exp(2j*np.pi*np.arange(n)/n);count=0
    for marks in it.product(range(n),repeat=3):
        A=np.eye(n,dtype=complex);B=A.copy()
        for j in marks:A=np.diag(Z**j)@V@A;B=np.diag(Z**j)@VQ@B
        expect=sum(Z[k]**sum(marks) for k in range(1,s+1));check(abs(np.trace(A)-np.trace(B)-expect)<1e-10,'exact scar phase decomposition');count+=1
    return count

if __name__=='__main__':
    rng=np.random.default_rng(20261228);cases=0;pairs=0;scars=0;worstoff=0.;worstres=0.;spectra=0;rateerr=0.
    for n in (3,5,7,9):
        U=random_u(n,rng)
        for s in (1,2) if n>=5 else (1,):
            V,VQ,ext,a=surgery(U,s);cases+=1
            cnt,off,res=check_pairings(U,VQ,ext,a,s);pairs+=cnt;worstoff=max(worstoff,off);worstres=max(worstres,res)
            if n<=5:scars+=scar_identity(U,V,VQ,ext,s)
    for n in (15,31,63,127):
        U=random_u(n,rng)
        for s in (1,2):
            V,VQ,ext,a=surgery(U,s);cases+=1
            B=U[np.ix_(ext,ext)]*VQ[np.ix_(ext,ext)].conj()
            e=la.eigvals(B);lam=e[np.argmin(abs(e-1))];rateerr=max(rateerr,np.sqrt(n)*abs(n*(1-lam)-s));spectra+=1
            check(abs(lam-a)<.2,'one-pair finite eigenvalue matches slow block to finite precision')
    check(rateerr<15,'scaled finite one-pair slow rate envelope')
    print(f'PASS {cases} exact surgeries, {pairs} tensor assignments, {scars} exact scar words, {spectra} independent mixed spectra; max N²offdiag={worstoff:.6g}, max N slow norm={worstres:.6g}, max scaled rate residual={rateerr:.6g}')
