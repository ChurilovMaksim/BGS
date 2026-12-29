#!/usr/bin/env python3
"""Independent finite unequal/overlapping ranks, dyadic Schur, concentration and complete Choi checks."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from fractions import Fraction as F
import math
import numpy as np
def ck(v,s):
    if not v:raise ArithmeticError(s)
def basis(r):
    # Plain shift-phase basis valid also for EVEN r.
    x=np.arange(r);Z=np.exp(2j*np.pi*x/r);V=[]
    for a,b in product(range(r),repeat=2):
        t=np.zeros((r,r),complex);t[x,(x+a)%r]=Z**b;V.append(t)
    return np.array(V)
def ham(rng,n,k):
    return np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]
def trace(x):return np.trace(x)
def rank_tests():
    rng=np.random.default_rng(411631);rn=0
    for n in (3,4,5,8,11):
        U=ham(rng,n,n);family=np.array([U@a for a in basis(n)]);pert=np.array([ham(rng,n,n) for _ in range(4)])
        fam=[family,pert];weights=[(1,0),(.97,.03),(.8,.2),(.5,.5)]
        for t,eta in weights:
            # Mixture of exact 1-design and arbitrary unitaries; safe covariance tolerance eta*N².
            eps=eta*n*n
            def phi(B):return sum(w*np.mean(Fm@B@Fm.conj().transpose(0,2,1),axis=0) for w,Fm in zip((t,eta),fam))
            for r,s in product(range(1,n+1),repeat=2):
                P0,Q0=ham(rng,n,r),ham(rng,n,s);P,Q=P0@P0.conj().T,Q0@Q0.conj().T
                if r>=s:
                    J=P0[:,:s]@Q0.conj().T;Ea=P0@basis(r)@P0.conj().T;M=J.conj().T@Ea;lhs=0.
                    for w,Fm in zip((t,eta),fam):
                        val=np.array([trace(m@W) for m in M for W in Fm]);lhs+=w*np.mean(abs(val)**2)
                    ck(abs(lhs-trace(P@phi(Q)).real/r)<2e-12,'rectangular Parseval without orthogonality P Q');rn+=1
                else:
                    # Explicit adjoint-law orientation check, avoiding a symmetry assumption on the random family.
                    J=Q0[:,:r]@P0.conj().T;Ea=Q0@basis(s)@Q0.conj().T;M=J.conj().T@Ea;lhs=0.
                    for w,Fm in zip((t,eta),fam):
                        val=np.array([trace(m@W.conj().T) for m in M for W in Fm]);lhs+=w*np.mean(abs(val)**2)
                    ck(abs(lhs-trace(P@phi(Q)).real/s)<2e-12,'adjoint law reverses rank orientation');rn+=1
                delta=abs(trace(P@phi(Q))-r*s/n)
                ck(delta<=min(min(r,s),eps*max(r,s))+2e-12,'rank pair tariff');rn+=1
    return rn
def dyadic():
    rng=np.random.default_rng(411632);nr=0
    for n in range(1,172):
        A=np.sort(np.exp(-rng.uniform(0,8,n)))[::-1];ranks=[];a=[];j=1
        while j<=n:
            ranks.append(j);a.append(np.sqrt(j)*A[j-1]);j*=2
        ck(np.dot(a,a)<=3*np.dot(A,A)+1e-12,'partial last block counted with padded rank');nr+=1
    for p in (1,2,3,7,30,50):
        e=2**(-p)
        for q in range(1,101):
            d=np.arange(-q,q+1);K=np.minimum(2.**(-abs(d)/2),e*2.**(abs(d)/2))
            ck(np.sum(K)<13*np.sqrt(e),'uniform rank-ratio Schur geometric kernel');nr+=1
    return nr
def concentration():
    c=0
    for s,p in ((3,1),(4,2),(5,2),(6,2),(6,3)):
        words=0;good=0
        for seq in product(range(s),repeat=2*p):
            cnt=np.bincount(seq,minlength=s)
            if np.all(cnt[cnt>0]!=1):good+=1
            words+=1
        up=sum(math.comb(s,t)*t**(2*p) for t in range(1,p+1))
        ck(good<=up<=(p+1)*math.comb(s,p)*p**(2*p),'singleton-free exact combinatorial enumeration');c+=1
    for d in (3,11,101):
        for p in (1,2,3,7):
            s=2000*p;ck(64*math.e*p/s<math.exp(-2),'uniform Hermitian-dilation moment tail');c+=1
    # Conditional ordered distinct samples are all equally likely in iid draws.
    for s,N in ((2,4),(3,5),(4,7)):
        dist=[x for x in product(range(N),repeat=s) if len(set(x))==s]
        ck(F(len(dist),N**s)>=1-F(s*(s-1)//2,N),'distinct sample probability and conditioning denominator');c+=1
    return c
def complete():
    rng=np.random.default_rng(411633);cnt=0
    for n in (2,3,4,5):
        d=n*n;U=ham(rng,n,n);W=ham(rng,n,n);a=.23;E=np.eye(n)
        F=a*np.kron(U.conj(),U)+(1-a)*np.outer(E.ravel(order='F'),E.ravel(order='F'))/n
        P=np.outer(E.ravel(order='F'),E.ravel(order='F'))/n
        rho=np.linalg.norm(F-P,2)
        for k in (1,2,5,8):
            # Insert true deterministic W between independent random pulse factors.
            G=np.kron(W.conj(),W)@F;H=np.linalg.matrix_power(G,k);Delta=H-P
            ck(np.linalg.norm(Delta,2)<=rho**k+1e-12,'interleaved first-moment contraction')
            J=Delta.reshape(n,n,n,n,order='F').transpose(0,2,1,3).reshape(d,d,order='F')
            ck(abs(np.linalg.norm(J)-np.linalg.norm(Delta))<1e-12 and np.linalg.norm(J,2)<=n*rho**k+2e-12,'Choi reshuffle and rank-dimensional norm')
            V=basis(n);C=V.transpose(0,2,1).reshape(d,d,order='C')/np.sqrt(n)
            ck(np.linalg.norm(C.conj().T@C-np.eye(d))<2e-12 and np.linalg.norm(n*C@J@C.conj().T,2)<=n*n*rho**k+2e-12,'ordinary trace Gram additional N')
            for h in (1,n,n+2):
                x=rng.normal(size=(h,n))+1j*rng.normal(size=(h,n));x/=np.linalg.norm(x)
                y=rng.normal(size=(h,n))+1j*rng.normal(size=(h,n));y/=np.linalg.norm(y)
                out=np.kron(x,np.eye(n))@J@np.kron(y.conj().T,np.eye(n))
                ck(np.linalg.svd(out,compute_uv=False).sum()<=n*rho**k+2e-12,'diamond arbitrary unequal Schmidt subspaces')
            cnt+=1
    return cnt
if __name__=='__main__':print('PASS: independent unequal-rank overlapping-projection tests',rank_tests(),'; dyadic rank Schur cases',dyadic(),'; singleton-free and no-replacement counters',concentration(),'; complete Choi/interleaving/ancilla controls',complete())
