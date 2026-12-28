#!/usr/bin/env python3
"""Finite constituent checks of actual static same-label pair gap mechanism.
Numerical finite conjugation fixtures validate exact linear-algebra identities,
not the native asymptotic gap (literal tau cannot be resolved in float).
An exact flat real comparator shows why the classical delay proof is needed.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as F
from math import sqrt
import numpy as np
import json


def norm(A):return np.linalg.norm(A,2)
def random_unitary(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()
def ortho_centered_diag(n):
    A=np.zeros((n,n-1),dtype=complex)
    for i in range(1,n):
        A[:i,i-1]=1/sqrt(i*(i+1));A[i,i-1]=-i/sqrt(i*(i+1))
    assert np.max(abs(A.conj().T@A-np.eye(n-1)))<1e-14
    return A

def exact_real_flat_comparator():
    h=[[1]]
    for _ in range(2):h=[r+r for r in h]+[r+[-x for x in r] for r in h]
    U=[[F(a,2) for a in row] for row in h];n=4
    assert all(sum(U[i][k]*U[j][k] for k in range(n))==int(i==j) for i in range(n) for j in range(n))
    T=[[x*x for x in row] for row in U]
    assert all(a==F(1,n) for row in T for a in row)
    # P has exact centered norm zero, but T fixes the constant vector.
    return int(all(sum(row)==1 for row in T))

def same_label_checks():
    rng=np.random.default_rng(4118);cases=0;worst=0.0;loss_ratio=0.0
    for n in (3,4,5,7,9):
      for _ in range(16):
        U=random_unitary(n,rng);P=abs(U)**2;T=U**2;e=np.ones(n)/sqrt(n);J=np.outer(e,e)
        rho=norm(P-J);assert rho<1-1e-10
        W=np.kron(U,U);idx=[i*n+i for i in range(n)];C=W[np.ix_(idx,idx)]
        assert np.max(abs(C-T))<1e-12
        assert norm(T)<=1+1e-12
        for _ in range(4):
            x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x)
            absx=abs(x);a=float(e@absx);yc=absx-a*e
            # Exact pointwise domination and mixing inequality behind
            # uniform energy marginals of near lossless states.
            assert np.max(abs(T@x)-P@absx)<1e-12
            normTx=np.linalg.norm(T@x);bound=1-(1-rho*rho)*np.linalg.norm(yc)**2
            assert normTx*normTx<=bound+1e-10
            tv=np.sum(abs(absx**2-1/n));assert tv<=2*np.linalg.norm(absx-e)+1e-10
            embed=np.zeros(n*n,dtype=complex);embed[idx]=x
            Y=W@embed;proj=np.zeros_like(Y);proj[idx]=Y[idx]
            ell1=np.linalg.norm(Y-proj);Z=W@proj;proj2=np.zeros_like(Z);proj2[idx]=Z[idx];ell2=np.linalg.norm(Z-proj2)
            loss=1-np.linalg.norm(T@T@x)**2
            assert abs(loss-ell1**2-ell2**2)<1e-10
            ratio=(np.linalg.norm(W@W@embed-proj2)/(ell1+ell2)) if ell1+ell2 else 0
            assert ratio<=1+1e-9;loss_ratio=max(loss_ratio,ratio)
            cases+=1;worst=max(worst,normTx**2/bound)
    return cases,float(worst),float(loss_ratio)

def static_checks():
    rng=np.random.default_rng(944);cases=0;worst_row=0.0;worst_compress=0.0;worst_trace=0.0
    for n in (3,4,5,6):
      for _ in range(10):
        U=random_unitary(n,rng);Q=np.kron(U,U.conj());T=U**2;G=np.kron(T,T.conj())
        diag=[i*n+i for i in range(n)];ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
        Pdiag=ortho_centered_diag(n);A=Pdiag.conj().T@Q[np.ix_(diag,diag)]@Pdiag
        B=Pdiag.conj().T@Q[np.ix_(diag,ext)];C=Q[np.ix_(ext,diag)]@Pdiag;D=Q[np.ix_(ext,ext)]
        assert norm(A)<1-1e-10
        S=D+C@np.linalg.solve(np.eye(n-1)-A,B)
        assert norm(S.conj().T@S-np.eye(len(ext)))<1e-10
        Sq=S**2;Dq=D**2;assert np.max(abs(Dq-G[np.ix_(ext,ext)]))<1e-12
        Z=S-D;er=max(np.max(np.linalg.norm(Z,axis=0)),np.max(np.linalg.norm(Z,axis=1)))
        assert norm(Sq-Dq)<=2*er+1e-10
        worst_row=max(worst_row,norm(Sq-Dq)/(2*er) if er else 0)
        assert norm(Sq)<=1+1e-10 and norm(Dq)<=1+1e-10
        # Any near lossless compressed square forces a near lossless full square.
        for _ in range(4):
            x=rng.normal(size=len(ext))+1j*rng.normal(size=len(ext));x/=np.linalg.norm(x);full=np.zeros(n*n,dtype=complex);full[ext]=x
            gx=G@full;tail=np.linalg.norm(gx[diag]);b2=np.linalg.norm(Dq@Dq@x);g2=np.linalg.norm(G@G@full)
            assert b2<=g2+tail+1e-10
            assert tail**2<=1-np.linalg.norm(Dq@x)**2+1e-10
            if g2+tail:worst_compress=max(worst_compress,b2/(g2+tail))
        # Complete repeated full-label records are the trace of the complex square.
        for d in (1,2,3):
            a=sum(np.prod([S[ws[(j+1)%d],ws[j]]**2 for j in range(d)]) for ws in product(range(len(ext)),repeat=d))
            b=np.trace(np.linalg.matrix_power(Sq,d));err=abs(a-b)
            assert err<1e-8*(1+abs(b));worst_trace=max(worst_trace,err);cases+=1
    return cases,float(worst_row),float(worst_compress),float(worst_trace)

if __name__=='__main__':
    print(json.dumps({'exact_real_flat_comparator':exact_real_flat_comparator(),'same_label_checks':same_label_checks(),'static_checks':static_checks(),'status':'PASS'},sort_keys=True))
