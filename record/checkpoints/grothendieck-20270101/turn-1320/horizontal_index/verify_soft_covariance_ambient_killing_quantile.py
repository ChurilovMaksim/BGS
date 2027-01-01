#!/usr/bin/env python3
"""Finite covariance coupling / quantile controls, not native dispersion proof."""
import numpy as np
from itertools import permutations, product
import json
rng=np.random.default_rng(411003)
cnt={}; errs={}
def check(label,x,scale=1,tol=2e-8):
    cnt[label]=cnt.get(label,0)+1; x=float(x); scale=max(1.,float(scale)); errs[label]=max(errs.get(label,0.),max(0.,x/scale))
    if x>tol*scale: raise RuntimeError(f'{label}: {x}, {scale}')
def basis(n):
    r=[]
    for i in range(1,n):
        a=np.zeros((n,n),complex); a[:i,:i]=np.eye(i); a[i,i]=-i; r.append(a*np.sqrt(n/(i*(i+1))))
    for i in range(n):
        for j in range(i):
            a=np.zeros((n,n),complex); a[i,j]=a[j,i]=np.sqrt(n/2); r.append(a)
            a=np.zeros((n,n),complex); a[i,j]=1j*np.sqrt(n/2); a[j,i]=-1j*np.sqrt(n/2); r.append(a)
    return np.array(r)
def haar(n):
    U,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); return U*np.diag(r)/np.maximum(abs(np.diag(r)),1e-300)
def rec(n,B):
    return np.array([[1j*(a@b-b@a) for b in B] for a in B])
def energy(C,R,Q,n):
    return np.einsum('ij,kl,ikab,jlab->',R,Q,C,C.conj()).real/n
def Dmat(C,Q,n):
    return np.einsum('kl,ikab,jlab->ij',Q,C,C.conj()).real/n
def cas(B,Q):
    return np.einsum('ij,iab,jbc->ac',Q,B,B)
def sqrtm(Q):
    w,u=np.linalg.eigh(Q); return (u*np.sqrt(np.maximum(w,0)))@u.T
def main():
    for n in [2,3,4,5]:
        B=basis(n); C=rec(n,B); d=len(B)
        for rep in range(10):
            # exact support full, R a normalized compression of sqrt Q, dominance guaranteed.
            X=rng.normal(size=(d,d)); Q=X@X.T; Q=Q/np.trace(Q); root=sqrtm(Q)
            W,_=np.linalg.qr(rng.normal(size=(d,max(1,d//2)))); R=root@W@W.T@root; c=1/np.trace(R); R*=c
            U=haar(n); A=np.einsum('aij,bji->ab',B,np.array([U@b@U.conj().T for b in B])).real/n
            Qp=A@Q@A.T; Rp=A@R@A.T; diff=A@root@A.T-root; h=np.vdot(diff,diff).real
            D=Dmat(C,Q,n); t=np.trace(R@D); M=np.linalg.eigvalsh(cas(B,Q))[-1]
            check('trace_energy',abs(t-energy(C,R,Q,n)))
            check('covariance_domination',np.linalg.eigvalsh(R-c*Q)[-1])
            check('physical_moment_domination',np.linalg.eigvalsh(cas(B,R)-c*cas(B,Q))[-1])
            check('covariance_coupling',energy(C,R,diff@diff.T,n)-4*c*M*h)
            check('rotated_mixed_gap',energy(C,R,Qp,n)-2*t-8*c*M*h)
            v0=energy(C,R,R,n); vg=energy(C,R,Rp,n)
            check('self_covariance_domination',v0-c*t)
            check('mixed_covariance_domination',vg-2*c*t-8*c*c*M*h)
            check('wick_coherent_bound',np.vdot(np.einsum('ik,kj,ijab->ab',R,A.T,C),np.einsum('ik,kj,ijab->ab',R,A.T,C)).real/n-v0-vg)
    # Exact qubit Clifford adjoint group; physical commutator norm 4|x cross y|^2.
    rot=[]
    for p in permutations(range(3)):
        for s in product([-1.,1.],repeat=3):
            U=np.eye(3)[list(p)]*np.array(s)[:,None]
            if np.linalg.det(U)>0:rot.append(U)
    B=basis(2); C=rec(2,B); kappa=8/3
    for _ in range(200):
        X=rng.normal(size=(3,3)); Q=X@X.T; Q/=np.trace(Q); root=sqrtm(Q)
        h=np.mean([np.linalg.norm(U@root@U.T-root)**2 for U in rot]); M=np.linalg.eigvalsh(cas(B,Q))[-1]; D=Dmat(C,Q,2); q=np.linalg.eigvalsh(Q)[0]
        Y=rng.normal(size=3); YY=np.outer(Y,Y); val=np.mean([energy(C,YY,U@YY@U.T,2) for U in rot])
        check('exact_qubit_dispersion',abs(val-kappa*np.dot(Y,Y)**2),np.dot(Y,Y)**2)
        for m in [1,2,3]:
            vals=np.linalg.eigvalsh(D); tau=np.mean(vals[:m])
            check('killing_quantile',kappa-7*tau/(m*q)-24*M*h/(m*q)**2)
            cap=max(14*vals[m-1]/(kappa*q),np.sqrt(48*M*h/kappa)/q)
            check('killing_count',m-cap)
    print(json.dumps({'status':'PASS','checks':sum(cnt.values()),'counts':cnt,'max_positive_residual':errs,'scope':'finite Gaussian covariance and exact qubit self-dispersion controls, no native analytical proof'},sort_keys=True,indent=2))
if __name__=='__main__':main()
