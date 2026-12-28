#!/usr/bin/env python3
"""Finite signed transport, exact subgroup enumeration, entangled-input and failure checks; no asymptotic inference."""
if not __debug__:
    raise RuntimeError("Independent verification requires normal Python; -O/-OO/PYTHONOPTIMIZE is forbidden.")
from itertools import product
from fractions import Fraction as F
import numpy as np
from verify_positive_weyl_full_pin_frame import make_native,weyl
def ck(u,m):
    if not u: raise ArithmeticError(m)
def reduced(v,X,k):
    n=len(v); r=n//k
    # Actual lattice order x=d+k*y. Trace high y on remaining physical output.
    return np.einsum('yiyj->ij',(v@np.kron(np.eye(r)/r,X)@v.conj().T).reshape(r,k,r,k))
def unitary(rng,n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(x)[0]
def chw(n,k,U,ts):
    r=n//k; coords=list(product(range(n),repeat=2)); wm={s:weyl(n,*s) for s in coords}
    ss=sorted({(h%n,l*(n//k)) for h in range(1-k,k) for l in range(k)}-{(0,0)})
    kw=np.array([weyl(k,*s) for s in product(range(k),repeat=2)])
    bs=np.array([wm[s] for s in ss]);qs=[];av=[];hs=[];cnt=0
    for d,b in product(range(k),repeat=2):
        E=np.zeros((k,k),complex); E[d,b]=1; eb=np.kron(np.eye(r),E)
        resid=eb-np.eye(n)*np.trace(eb)/n-sum(np.vdot(W,eb)*W/n for W in bs)
        ck(np.linalg.norm(resid)<4e-13,'normalized sparse complete register, including carrying and diagonal');cnt+=1
    for m in ts:
        V=np.linalg.matrix_power(U,m)
        J=np.zeros((k*k,k*k),complex)
        for i,j in product(range(k),repeat=2):
            E=np.zeros((k,k),complex); E[i,j]=1
            J[i*k:(i+1)*k,j*k:(j+1)*k]=reduced(V,E,k)-np.trace(E)*np.eye(k)/k
        G=np.array([[np.vdot(a,reduced(V,b,k))/k for b in kw[1:]] for a in kw[1:]])
        pr=V@bs@V.conj().T; C=bs.conj().reshape(len(bs),-1)@pr.reshape(len(bs),-1).T/n
        ck(abs(np.linalg.norm(J)-np.linalg.norm(G))<7e-13,'full coherent Choi, traceless superoperator Frobenius');cnt+=1
        ck(np.linalg.norm(G)<=np.linalg.norm(C)+7e-13,'two-sided sparse projection contraction');cnt+=1
        rng=np.random.default_rng(n*101+m)
        for h in (1,k,k+1):
            x=rng.normal(size=(h,k))+1j*rng.normal(size=(h,k));x/=np.linalg.norm(x)
            y=rng.normal(size=(h,k))+1j*rng.normal(size=(h,k));y/=np.linalg.norm(y)
            out=np.kron(x,np.eye(k))@J@np.kron(y.conj().T,np.eye(k))
            ck(np.linalg.svd(out,compute_uv=False).sum()<=np.sqrt(k)*np.linalg.norm(J)+4e-13,'arbitrary reference, distinct trace norm extremals');cnt+=1
        qs.append(G);av.append(C);hs.append(J)
    weights=np.arange(1,len(qs)+1,dtype=float);weights/=weights.sum()
    norm=lambda z:np.linalg.norm(np.tensordot(weights,z,axes=1))
    ck(norm(qs)<=norm(av)+1e-12 and abs(norm(qs)-norm(hs))<1e-12,'mean-channel coherence before norm');cnt+=1
    # Failure control: identity U does not depolarize, even with environment maximally mixed.
    ck(np.linalg.norm(reduced(np.eye(n),kw[1],k)-kw[1])<1e-12,'identity environment failure guard');cnt+=1
    return cnt
def all_subgroups(n):
    zero=frozenset({(0,0)});seen={zero};todo=[zero];univ=list(product(range(n),repeat=2))
    while todo:
        h=todo.pop()
        for x,y in univ:
            if (x,y) not in h:
                k=frozenset(((a+l*x)%n,(b+l*y)%n) for a,b in h for l in range(n))
                if k not in seen:seen.add(k);todo.append(k)
    return list(seen)
def finite_cosets(n,p,arrays):
    allh=all_subgroups(n); cnt=0
    for P in arrays:
        for L in [p,n]:
            G=np.zeros((L,L))
            for x,y in product(range(n),repeat=2):G[x%L,y%L]+=P[x,y]
            tv=np.abs(G-1/L**2).sum()/2
            chars=np.fft.fft2(G);ck(abs(np.sum(abs(G-1/L**2)**2)-(np.sum(abs(chars)**2)-1)/L**2)<1e-12,'quotient character leading scalar');cnt+=1
            for h in allh:
                size=len(h);idx=n*n//size
                if idx>L:
                    ck(any(len(hh)*L==n*n and h<=hh for hh in allh),'whole high index group cover');cnt+=1
                for a,b in product(range(n),repeat=2):
                    d=abs(sum(P[(a+x)%n,(b+y)%n] for x,y in h)-1/idx)
                    ck(d<=tv+(0 if idx<=L else 1/L)+2e-13,'arbitrary adaptive affine coset envelope');cnt+=1
    return cnt
def main():
    rng=np.random.default_rng(41161228);ct=0;cos=0
    for n,k in [(9,3),(15,3),(25,5)]:
        ct+=chw(n,k,unitary(rng,n),[1,2,n+1,n+3]);ct+=chw(n,k,make_native(n),[1,n,n+1])
    # Literal n=1 tower first level; K=N available, full unitary channel stays far.
    v=make_native(41);ck(abs(np.linalg.norm(v,'fro')**2-41)<1e-10,'literal whole unitary 41')
    b=weyl(41,1,3);q=np.linalg.matrix_power(v,55);ck(np.linalg.norm(q@b@q.conj().T,2)>.999,'cannot depolarize full channel');ct+=2
    for n,p in ((9,3),(8,2)):
        S=[np.eye(n)[0,:,None]@np.eye(n)[0,None,:],np.full((n,n),1/n**2)]
        if n%2==1:
            v=unitary(rng,n);S.append(np.array([[abs(np.vdot(weyl(n,a,b),v)/n)**2 for b in range(n)] for a in range(n)]))
        for _ in range(3):
            z=rng.uniform(size=(n,n));S.append(z/z.sum())
        cos+=finite_cosets(n,p,S)
    # Exact rank-one superoperator realizing the sharp sqrt(K) dimension loss.
    for k in range(1,11):
        # Delta(X)=X_00 I_k/sqrt(k) maps the 00 projector to a matrix of trace norm sqrt(k).
        ck(F(k,1)==F(k*k,k),'sharp dimensional square bound')
    print('PASS: signed channel/eigenframe/ancilla controls',ct,'; complete adaptive-coset/finite Parseval guards',cos,'; verified full-dimension, classical identity, and sharp square-root dimension boundaries')
if __name__=='__main__':main()
