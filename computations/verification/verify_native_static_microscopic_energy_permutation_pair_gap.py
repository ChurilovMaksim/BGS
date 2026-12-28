#!/usr/bin/env python3
"""Finite constituent checks of microscopic-energy-tight same-orientation
static label-permutation pair deletion. Exact sorted-energy counting and
finite matrix identities, not native asymptotic semiclassical gap simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as F
import random,json
import numpy as np


def exact_shift_controls():
    rng=random.Random(606);shift_cases=composition_cases=0;worst=F(0)
    for N in range(2,50):
        E=sorted(F(rng.randint(-400,600),1000) for _ in range(N));span=E[-1]-E[0]
        for h in range(-N+1,N):
            sig=[(j+h)%N for j in range(N)]
            total=sum(abs(E[sig[i]]-E[i]) for i in range(N))
            assert total<=2*abs(h)*span
            if h and span:worst=max(worst,total/(2*abs(h)*span))
            shift_cases+=1
            for R in [F(1,10),F(1),F(5),F(20)]:
                bad=sum(N*abs(E[sig[i]]-E[i])>R for i in range(N))
                assert R*bad<=N*total
        # Relative permutation tightness union bound, exact reindexing.
        for _ in range(16):
            a=list(range(N));b=list(range(N));rng.shuffle(a);rng.shuffle(b)
            inv=[a.index(i) for i in range(N)];rel=[b[inv[i]] for i in range(N)]
            for R in [F(1),F(N,5),F(N,2)]:
                bad=sum(N*abs(E[rel[i]]-E[i])>R for i in range(N))
                aa=sum(N*abs(E[a[j]]-E[j])>R/2 for j in range(N))
                bb=sum(N*abs(E[b[j]]-E[j])>R/2 for j in range(N))
                assert bad<=aa+bb;composition_cases+=1
    return shift_cases,composition_cases,float(worst)


def norm(A):return np.linalg.norm(A,2)
def random_unitary(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()
def ortho_centered_diag(n):
    A=np.zeros((n,n-1),dtype=complex)
    for i in range(1,n):
        A[:i,i-1]=1/np.sqrt(i*(i+1));A[i,i-1]=-i/np.sqrt(i*(i+1))
    return A

def graph_checks():
    rng=np.random.default_rng(591);cases=0;worst_bound=0.;worst_marg=0.
    for n in (3,4,5,7,9):
      for _ in range(12):
        U=random_unitary(n,rng);P=abs(U)**2;e=np.ones(n)/np.sqrt(n);J=np.outer(e,e)
        rho=norm(P-J);assert rho<1-1e-10
        for h in (1,2,-1):
            sig=(np.arange(n)+h)%n;Usig=U[np.ix_(sig,sig)];Psig=P[np.ix_(sig,sig)];Q=(P+Psig)/2;T=U*Usig
            assert norm(Q-J)<=rho+1e-12 and np.max(abs(T)-Q)<1e-12
            W=np.kron(U,U);idx=[i*n+sig[i] for i in range(n)];C=W[np.ix_(idx,idx)]
            assert np.max(abs(C-T))<1e-12
            for _ in range(2):
                x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x)
                x1=T@x;x2=T@x1
                for y,z in ((x,x1),(x1,x2)):
                    r=abs(y);b=Q@r;a=abs(z);assert np.max(a-b)<1e-12
                    assert np.linalg.norm(b-a)**2<=np.linalg.norm(b)**2-np.linalg.norm(a)**2+1e-10
                    if np.linalg.norm(y)>1e-12:
                        yn=y/np.linalg.norm(y);yc=abs(yn)-(e@abs(yn))*e;bound=1-(1-rho*rho)*np.linalg.norm(yc)**2
                        assert (np.linalg.norm(z)/np.linalg.norm(y))**2<=bound+1e-10;worst_bound=max(worst_bound,float((np.linalg.norm(z)/np.linalg.norm(y))**2/bound))
                worst_marg=max(worst_marg,float(np.linalg.norm(abs(x1)-Q@abs(x))))
                full=np.zeros(n*n,dtype=complex);full[idx]=x;Y=W@full;Yp=np.zeros_like(Y);Yp[idx]=Y[idx];Z=W@Yp;Zp=np.zeros_like(Z);Zp[idx]=Z[idx]
                assert abs(1-np.linalg.norm(x2)**2-np.linalg.norm(Y-Yp)**2-np.linalg.norm(Z-Zp)**2)<1e-10
                cases+=1
    return cases,worst_bound,worst_marg

def pair_seam_checks():
    rng=np.random.default_rng(723);row_cases=trace_cases=0;worst_row=0.;worst_trace=0.
    for n in (3,4,5):
      for _ in range(6):
        U=random_unitary(n,rng);Q=np.kron(U,U.conj());ext=[(i,j) for i in range(n) for j in range(n) if i!=j];ep=[i*n+j for i,j in ext];diag=[i*n+i for i in range(n)];R=len(ext);E={p:k for k,p in enumerate(ext)}
        Pdiag=ortho_centered_diag(n);A=Pdiag.conj().T@Q[np.ix_(diag,diag)]@Pdiag
        B=Pdiag.conj().T@Q[np.ix_(diag,ep)];C=Q[np.ix_(ep,diag)]@Pdiag;D=Q[np.ix_(ep,ep)];S=D+C@np.linalg.solve(np.eye(n-1)-A,B)
        for h in (1,-1):
            sig=(np.arange(n)+h)%n;perm=[E[(sig[i],sig[j])] for i,j in ext]
            HS=S*S[np.ix_(perm,perm)];HD=D*D[np.ix_(perm,perm)];Ts=U*U[np.ix_(sig,sig)];GG=np.kron(Ts,Ts.conj())
            assert np.max(abs(HD-GG[np.ix_(ep,ep)]))<1e-12
            er=max(np.max(np.linalg.norm(S-D,axis=0)),np.max(np.linalg.norm(S-D,axis=1)))
            assert norm(HS-HD)<=2*er+1e-10;worst_row=max(worst_row,float(norm(HS-HD)/(2*er)))
            assert norm(HS)<=1+1e-10
            W=np.kron(S,S);idx=[i*R+perm[i] for i in range(R)];Pgraph=np.zeros((R*R,R*R),dtype=complex);Pgraph[idx,idx]=1
            assert np.max(abs(W[np.ix_(idx,idx)]-HS))<1e-12;row_cases+=1
            # Nuclear trace identity for unequal (permuted) paths with free seams.
            # Rank-one history matrices can be enumerated independently.
            sw=np.arange(R*R).reshape(R,R).T.reshape(-1)
            for d in (1,2):
              for r1,r2 in ((0,0),(1,2),(2,0)):
                left=np.linalg.matrix_power(S,r2);right=np.linalg.matrix_power(S,r1);direct=0j
                for ws in product(range(R),repeat=d):
                    M=np.eye(R,dtype=complex);Mp=np.eye(R,dtype=complex)
                    for p in ws:
                        M2=np.zeros_like(M);M2[p,:]=(S@M)[p,:];M=M2
                        p2=perm[p];M2=np.zeros_like(Mp);M2[p2,:]=(S@Mp)[p2,:];Mp=M2
                    direct+=np.trace(left@M@right@Mp)
                mat=np.kron(left,right)@np.linalg.matrix_power(Pgraph@W,d)
                folded=np.trace(mat[sw,:]);err=abs(direct-folded)
                assert err<1e-9*(1+abs(direct));worst_trace=max(worst_trace,float(err));trace_cases+=1
    return row_cases,trace_cases,worst_row,worst_trace

if __name__=='__main__':
    print(json.dumps({'exact_sorted_shift_and_relative_counts':exact_shift_controls(),'same_energy_graph_norm_and_loss_checks':graph_checks(),'static_graph_row_and_noncommuting_seam_checks':pair_seam_checks(),'status':'PASS'},sort_keys=True))
