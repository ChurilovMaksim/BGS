#!/usr/bin/env python3
"""Finite real-Hermitian metric spectrum, including nonnormal native-style C comparators.
FM021's actual literal gap is an inherited analytic result, not a random matrix assertion.
"""
import sys
if not __debug__:raise SystemExit('optimized mode refused')
import numpy as np
import scipy.linalg as la

def need(c,m):
    if not c:raise RuntimeError(m)
def hermitian_basis(n):
    # Helmert centered diagonal basis; ordinary Frobenius normalized here, a common factor cancels.
    a=[]
    for k in range(1,n):
        x=np.zeros(n);x[:k]=1/np.sqrt(k*(k+1));x[k]=-k/np.sqrt(k*(k+1));a.append(np.diag(x).astype(complex))
    for i in range(n):
        for j in range(i+1,n):
            X=np.zeros((n,n),complex);X[i,j]=X[j,i]=1/np.sqrt(2);a.append(X)
            X=np.zeros((n,n),complex);X[i,j]=1j/np.sqrt(2);X[j,i]=-1j/np.sqrt(2);a.append(X)
    return np.array(a)

if __name__=='__main__':
    rng=np.random.default_rng(20261228);cases=0;worst=0.;nonnormal=0
    for n in (3,5,7,9):
        E=hermitian_basis(n);d=len(E);k=n-1
        for trial in range(8):
            if trial==0:U=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
            else:U=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            Q=np.array([[np.vdot(a,U@b@U.conj().T).real for b in E] for a in E]);need(la.norm(Q.T@Q-np.eye(d))<1e-10,'real HS unitary action')
            C=Q[:k,:k];F=Q[k:,:k];R=la.inv(np.eye(k)-C);A=F@R;T=np.column_stack([A,np.eye(d-k)]);G=T.T@T/2
            ev=la.eigvalsh(G);enh=la.eigvalsh((R+R.T)/2);target=np.sort(np.r_[np.zeros(k),np.ones((n-1)**2)/2,enh]);err=max(abs(ev-target));worst=max(worst,err);need(err<2e-10,'full eigenvalue and multiplicity classification')
            need(la.norm(A.T@A-(R+R.T-np.eye(k)))<1e-10,'exact nonnormal resolvent identity')
            th=la.norm(C,2);need(min(enh)>=1/(1+th)-1e-11 and max(enh)<=1/(1-th)+1e-11,'enhanced bound')
            gauge=(np.eye(d)-Q)[:,:k];need(la.norm(T@gauge)<1e-10 and la.svdvals(gauge)[-1]>1e-6,'gauge nullspace full rank')
            nullA=la.null_space(A.T);vectors=np.vstack([np.zeros((k,nullA.shape[1])),nullA]);need(la.norm(G@vectors-vectors/2)<1e-10,'double-zero exact half eigenspace')
            need(la.norm(Q.T[:k,:]@vectors)<1e-10,'double diagonal zero')
            if trial==0:need(max(abs(enh-1))<1e-10,'bare flat kernel enhanced unit rate')
            if la.norm(C@C.T-C.T@C)>1e-5:nonnormal+=1
            cases+=1
    need(nonnormal>=10,'nontrivial nonnormal checks')
    print(f'PASS {cases} full real-Hermitian metric spectra, {nonnormal} genuinely nonnormal C matrices, exact gauge/half/flat-rate eigenspaces; max spectral error={worst:.3g}')
