#!/usr/bin/env python3
"""Independent finite trimmed one-body, matrix POVM Fejer, unequal-rank Cheeger and phase controls."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from fractions import Fraction as F
import math
import numpy as np
def ck(v,s):
    if not v:raise ArithmeticError(s)
def ham(rng,n,k):return np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]
def partial(X,n):
    A=X.reshape(n,n,n,n);return np.einsum('ijik->jk',A),np.einsum('ijkj->ik',A)
def pos_sqrt(X):
    z,U=np.linalg.eigh(X);return (U*np.sqrt(np.maximum(z,0)))@U.conj().T
def trim():
    rng=np.random.default_rng(411718);ct=0
    for n in (3,5,7):
        for d in (1,2,min(6,n*n)):
            for typ in range(8):
                J=ham(rng,n*n,d)
                if typ%2==0:
                    # adversarial biased density with tiny first leg effective support.
                    J=ham(rng,n*n,d);J[n:]*=.03;J=np.linalg.qr(J)[0]
                E=J@J.conj().T/d;rho1,rho2=partial(E,n);Gs=[]
                for A in (rho1,rho2):
                    lam,U=np.linalg.eigh(A);mask=lam<=2/n+1e-14;G=U[:,mask]@U[:,mask].conj().T;Gs.append(G)
                    ck(np.trace((np.eye(n)-G)@A).real<=2*np.linalg.svd(A-np.eye(n)/n,compute_uv=False).sum()+2e-12,'upper one-body density discard tariff')
                # partial() returns second then first.
                G=np.kron(Gs[1],Gs[0]);EG=G@E@G
                ck(max(np.linalg.eigvalsh(A)[-1] for A in partial(EG,n))<=2/n+2e-12,'other-leg compression preserves marginal domination')
                lost=1-np.trace(EG).real
                ck(abs(lost-np.linalg.norm((np.eye(n*n)-G)@J)**2/d)<2e-12,'unnormalized trimmed mass, no multiplying by d')
                ct+=1
    return ct
def fejer():
    rng=np.random.default_rng(411719);cnt=0
    for d in (2,4,8):
        n=27;pos=rng.uniform(size=(n,2));X=[ham(rng,d,2)@np.diag(rng.uniform(size=2))@ham(rng,2,2) for _ in range(n)]
        M=np.array([A@A.conj().T for A in X]);M/=2*np.linalg.norm(M.sum(axis=0),2)
        ck(np.linalg.norm(M.sum(axis=0),2)<=1,'POVM total subidentity')
        for S in (2,3,7):
            L=list(product(range(-S,S+1),repeat=2));w=np.array([(S+1-abs(a))*(S+1-abs(b))/(S+1)**4 for a,b in L]);vals=np.exp(2j*np.pi*np.array(L)@pos.T);mat=np.einsum('kn,nij->kij',vals,M)
            lhs=np.sum(w*np.sum(abs(mat)**2,axis=(1,2)))/d;u=pos[:,None,:]-pos[None,:,:]
            f=np.prod(np.abs(np.sum(np.exp(2j*np.pi*u[...,None]*np.arange(S+1)),axis=-1)/(S+1))**2,axis=-1)
            E=np.einsum('aij,bji->ab',M,M).real
            ck(np.min(E)>-1e-12 and abs(lhs-np.sum(f*E)/d)<2e-12,'matrix-valued normalized Fejer Parseval noncommuting positive atoms')
            for r in (.05,.12,.3):
                dist=np.max(abs((u+.5)%1-.5),axis=-1);near=dist<=r;mass=np.max(near@np.trace(M,axis1=-2,axis2=-1).real)
                ck(lhs<=mass+1/(4*(S+1)**2*r*r)+1e-12,'far total trace bound ≤1 not d');cnt+=1
    return cnt
def cheeger():
    cnt=0
    # Algebraic crossing formula for all possible unequal ranks and η.
    for D in (3,7,23):
      for e in (F(1,7),F(2,5),F(3,4)):
        for h,k in product(range(D+1),repeat=2):
            cross=F(h+k)-2*min(h,k,(1-e)*max(h,k))
            ck(cross>=e*(h+k)/2,'exact rectangular crossing bound incl zero rank');cnt+=1
    rng=np.random.default_rng(411720)
    for n in (9,17,31):
        u=np.sort(rng.uniform(size=n))[::-1];v=np.sort(rng.uniform(size=n))[::-1];u/=np.linalg.norm(u);v/=np.linalg.norm(v)
        raw=rng.random((n,n));P=raw
        for _ in range(100):P=P/P.sum(axis=0);P=(P.T/P.sum(axis=1)).T
        ck(max(np.max(abs(P.sum(axis=0)-1)),np.max(abs(P.sum(axis=1)-1)))<1e-12,'bistochastic finite fixture')
        for D in (2,4,7):
            t=1/math.sqrt(D+1);x=np.maximum(u-t,0);y=np.maximum(v-t,0);H=np.dot(x,x)+np.dot(y,y);E=np.sum(P*(u[:,None]-v[None,:])**2)
            lhs=np.sum(P*abs(x[:,None]**2-y[None,:]**2))
            ck(np.count_nonzero(x)<=D and np.count_nonzero(y)<=D and lhs<=math.sqrt(2*H*E)+1e-12,'coarea Cauchy and at most D active coefficients')
            # Exact layer-cake integration over levels of both squared arrays.
            levels=sorted(set([0.,*x**2,*y**2]));s=0.
            for a,b in zip(levels,levels[1:]):
                X=x*x>(a+b)/2;Y=y*y>(a+b)/2
                s+=(b-a)*(np.sum(X)+np.sum(Y)-2*np.sum(P[np.ix_(X,Y)]))
            ck(abs(s-lhs)<2e-12,'exact finite two-sided level cut formula');cnt+=1
    return cnt
if __name__=='__main__':print('PASS: independent density trim/marginal guards',trim(),'; matrix positive Fejer and normalized tails',fejer(),'; exact unequal-rank and level-cut Schmidt mass tests',cheeger())
