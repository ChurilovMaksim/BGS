#!/usr/bin/env python3
"""Finite rank and nonnormal Schur constituent controls for collective total-hop spectral mass."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def flat_rank():
    rng=np.random.default_rng(5161);cases=[]
    for n in (3,5,7):
        grid=np.arange(n)
        offsets=(grid[None,:]-grid[:,None]).ravel()%n
        inds=np.flatnonzero((offsets[:,None]+offsets[None,:]).ravel()%n==0)
        require(len(inds)==n**3,'exact full total-hop dimension')
        for mode in ('flat','generic'):
            if mode=='flat':
                U=np.exp(2j*np.pi*grid[:,None]*grid[None,:]/n)/np.sqrt(n)
            else:
                U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            c=np.sqrt(n)*np.max(abs(U))
            Q=np.kron(U,U.conj())
            V=np.kron(Q,Q)
            A=V[np.ix_(inds,inds)]
            hs2=float(np.linalg.norm(A,'fro')**2)
            require(hs2<=c**8*n*n+1e-10,'actual coordinate entry HS rank bound')
            if mode=='flat':
                require(abs(hs2-n*n)<1e-10,'sharp flat-entry HS count')
            for m in (1,2,3):
                B=np.linalg.matrix_power(A,m)
                sv=np.linalg.svd(B,compute_uv=False)
                eps=.1
                r=np.count_nonzero(sv>=1-eps)
                require(r*(1-eps)**2<=hs2+1e-10,'near-unit singular rank count at any power')
            cases.append([n,mode,hs2])
    return cases


def schur_loss():
    rng=np.random.default_rng(5162);mx=0.;cases=0
    for d in (7,13,31):
        for eps in (.003,.01,.05,.2):
            r=d//2
            # Deliberately nonnormal invariant near-peripheral block with
            # exact chosen upper triangular diagonal.
            phase=np.exp(2j*np.pi*rng.random(r))
            near=np.diag((1-eps/2)*phase)+eps/4*np.diag(np.ones(r-1),1)
            far=.5*np.eye(d-r,dtype=complex)
            T=np.zeros((d,d),complex);T[:r,:r]=near;T[r:,r:]=far
            U,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            T=U@T@U.conj().T
            require(np.linalg.norm(T,2)<=1+1e-12,'nonnormal contraction')
            losses=np.array([1-np.linalg.norm(T@T@U[:,i])**2 for i in range(r)])
            bound=4*eps*r
            require(float(np.sum(losses))<=bound+1e-12,'averaged two-step loss through orthonormal Schur basis')
            mx=max(mx,float(np.sum(losses))/bound)
            # Algebraic trace tail vs HS-square estimate.
            eig=np.linalg.eigvals(T);m=20
            tail=eig[np.abs(eig)<1-eps]
            require(abs(np.sum(tail**m))<=(1-eps)**(m-2)*np.linalg.norm(T,'fro')**2+1e-12,
                    'far eigenvalue trace estimate')
            cases+=1
    return {'cases':cases,'maximum_loss_over_bound':mx}


if __name__=="__main__":
    print(json.dumps({'flat_rank':flat_rank(),'nonnormal_schur':schur_loss(),'status':'PASS'},sort_keys=True))
