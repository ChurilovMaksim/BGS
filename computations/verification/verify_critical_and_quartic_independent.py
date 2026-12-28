#!/usr/bin/env python3
"""Independent numerical graph-generator/direct-mark checks; no native asymptotic inference."""
import itertools as it
import numpy as np
import scipy.linalg as la
from math import factorial

def need(ok,msg):
    if not ok: raise ArithmeticError(msg)

def close(a,b,tol,msg):need(np.max(np.abs(np.asarray(a)-np.asarray(b)))<tol,msg)

def unit(n,rng):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(A);return Q @ np.diag(np.diag(R)/np.abs(np.diag(R)))

def gamma(U,D):
    n=len(U);C=abs(U)**2;h=(U@D@U.conj().T).diagonal();x=np.diag(la.solve(np.eye(n)-C+np.ones((n,n))/n,h));A=U@(D+x)@U.conj().T;off=A-np.diag(np.diag(A)); g=np.vdot(D,D).real/(2*n)+np.vdot(D,x).real/n;close(g,np.vdot(off,off).real/(2*n),3e-11,'incorrect quadratic gauge');return g,x

def data(n,p,q):
    ix=np.array([i for i in it.product(range(n),repeat=p+q) if (sum(i[:p])-sum(i[p:]))%n==0]);return ix

def sub(letters,ix):
    B=np.ones((len(ix),len(ix)),complex)
    for i,W in enumerate(letters):B*=W[np.ix_(ix[:,i],ix[:,i])]
    return B

def deriv(U,D,ix,r,a):
    A=[(U if i<r else U.conj()) for i in range(2*r)];G=[1j*U@D for i in a];H=[-U@D@D/2 for i in a]
    B0=sub(A,ix);B1=np.zeros_like(B0);B2=np.zeros_like(B0)
    for j,M,T in zip(a,G,H):
        L=A.copy();L[j]=(M if j<r else M.conj());B1+=sub(L,ix);L[j]=(T if j<r else T.conj());B2+=sub(L,ix)
    for j,k in it.combinations(a,2):
        L=A.copy();L[j]=(1j*U@D if j<r else (1j*U@D).conj());L[k]=(1j*U@D if k<r else (1j*U@D).conj());B2+=sub(L,ix)
    return B0,B1,B2

def main():
    rng=np.random.default_rng(20261228);ct=0;direct=0;quart=0;maxerr=0
    for n in (3,5):
        U=unit(n,rng);V=unit(n,rng);D=V@np.diag(np.linspace(-.9,.9,n))@V.conj().T;g,x=gamma(U,D);need(g>0,'nondegenerate failed')
        for r in (1,2):
            ix=data(n,r,r);perms=list(it.permutations(range(r)));Us=np.stack([np.array([all(z[i]==z[r+pi[i]] for i in range(r)) for z in ix])/n**(r/2) for pi in perms],axis=1);gram=Us.conj().T@Us;Pi=Us@la.solve(gram,Us.conj().T);I=np.eye(len(ix));J=I-Pi;B0=sub([U]*r+[U.conj()]*r,ix);R=la.inv(I-J@B0@J)
            for pat in it.product(range(2),repeat=2*r):
                a=[i for i,b in enumerate(pat) if b];_,B1,B2=deriv(U,D,ix,r,a);K=Us.conj().T@(B2+B1@J@R@J@B1)@Us;tc=np.array([sum(int(pat[i]!=pat[r+pi[i]]) for i in range(r)) for pi in perms]);err=np.max(abs(np.diag(K)+tc*g));maxerr=max(maxerr,float(err));close(np.diag(K),-tc*g,2e-11,'K diagonal mismatch');close(Us.conj().T@B1@Us,0,1e-11,'linear drift');ct+=1
                if n==3:
                    eps=.084;v=U@la.expm(1j*eps*D);letters=[(v if flag else U) for flag in pat];bt=sub(letters[:r]+[t.conj() for t in letters[r:]],ix); val=np.trace(bt@bt);Z=np.exp(2j*np.pi*np.arange(n)/n);directval=0j
                    for t,s in it.product(range(n),repeat=2):
                        traces=[np.trace((Z**t)[:,None]*L@((Z**s)[:,None]*L)) for L in letters];directval+=np.prod(traces[:r])*np.prod(np.conj(traces[r:]))/n**2
                    close(val,directval,2e-11,'direct marks mismatch');direct+=1
        X=np.diag(np.sign(rng.normal(size=n)));Y=U.conj().T@X@U;D=Y-X;H=(X@Y-Y@X)/(2j);g0,_=gamma(U,D);gg,_=gamma(U,H);close(g0,0,2e-11,'gauge tangent not null');close(gg,np.linalg.norm(X@Y-Y@X)**2/(8*n),2e-11,'quartic rate');
        for eps in [.06,.03,.015,.0075]:
            E=la.expm(1j*eps*X);V=U@la.expm(1j*eps*D);LV=U.conj().T@E.conj().T@V@E;H_e=la.logm(LV)/(1j*eps**2);need(la.norm(H_e-H,2)<eps*4,'BCH sign/coefficient');c=gamma(U,H_e)[0];need(abs(c-gg)<eps,'rate convergence');Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));w1=Z@V@Z@Z@V;w2=Z@E.conj().T@V@E@Z@Z@E.conj().T@V@E;close(np.trace(w1),np.trace(w2),1e-11,'marked conjugacy');quart+=1
        # All-sign exact-index fourth contraction vs explicit enumeration.
        B=abs(U)**2;samples=[]
        for signs in it.product((-1,1),repeat=n):
            X=np.diag(signs);Y=U.conj().T@X@U;t=np.trace(X@Y@X@Y)/n;samples.append(t.real);close(np.linalg.norm(X@Y-Y@X)**2/n,2-2*t,5e-14,'commutator')
        cross=sum(U[i,i].conj()*U[i,j]*U[j,j].conj()*U[j,i] for i,j in it.product(range(n),repeat=2))/n;formula=np.sum(B*B)/n+2*cross.real-2*np.sum(B.diagonal()**2)/n;close(np.mean(samples),formula,1e-13,'Rademacher pairing double count')
    print(f'PASS {ct} mixed second-order generator assignments at N=3,5, r=1,2 (maximum diagonal error {maxerr:.3g}); {direct} direct common-mark checks; {quart} quartic BCH/gauge checks; all 40 sign patterns and exact 4-index contraction matches. Finite illustration only.')
if __name__=='__main__':main()
