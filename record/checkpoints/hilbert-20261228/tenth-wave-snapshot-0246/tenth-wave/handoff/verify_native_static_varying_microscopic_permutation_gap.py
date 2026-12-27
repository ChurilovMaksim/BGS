#!/usr/bin/env python3
"""Finite constituent tests for varying static microscopic permutation graphs.
Checks independent row/column permutations, graph losses and varying-fold
records. Not a numerical native semiclassical gap simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json
import numpy as np

def norm(A):return np.linalg.norm(A,2)
def random_unitary(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()
def ortho_centered_diag(n):
    A=np.zeros((n,n-1),dtype=complex)
    for i in range(1,n):
        A[:i,i-1]=1/np.sqrt(i*(i+1));A[i,i-1]=-i/np.sqrt(i*(i+1))
    return A

def triple_controls():
    rng=np.random.default_rng(744);cases=0;worst=0.
    for n in (3,4,5,7,9):
      for _ in range(18):
        U=random_unitary(n,rng);P=abs(U)**2;e=np.ones(n)/np.sqrt(n);J=np.outer(e,e);rho=norm(P-J);W=np.kron(U,U)
        sig=[rng.permutation(n) for _ in range(3)];idx=[[i*n+s[i] for i in range(n)] for s in sig]
        Ts=[]
        for a,b in zip(sig,sig[1:]):
            X=U[np.ix_(b,a)];T=U*X;env=(P+abs(X)**2)/2
            assert norm(env-J)<=rho+1e-12 and np.max(abs(T)-env)<1e-12;Ts.append(T)
        assert np.max(abs(Ts[0]-W[np.ix_(idx[1],idx[0])]))<1e-12
        assert np.max(abs(Ts[1]-W[np.ix_(idx[2],idx[1])]))<1e-12
        assert norm(Ts[0])<=1+1e-12 and norm(Ts[1])<=1+1e-12
        for _ in range(3):
            x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x);x1=Ts[0]@x;x2=Ts[1]@x1
            full=np.zeros(n*n,dtype=complex);full[idx[0]]=x;y=W@full;y1=np.zeros_like(y);y1[idx[1]]=y[idx[1]];z=W@y1;z1=np.zeros_like(z);z1[idx[2]]=z[idx[2]]
            assert np.max(abs(x2-z1[idx[2]]))<1e-12
            l1=np.linalg.norm(y-y1);l2=np.linalg.norm(z-z1);loss=1-np.linalg.norm(x2)**2
            assert abs(loss-l1*l1-l2*l2)<1e-10
            for u,v in ((x,x1),(x1,x2)):
                yu=abs(u)-e*(e@abs(u));assert np.linalg.norm(v)**2<=np.linalg.norm(u)**2-(1-rho*rho)*np.linalg.norm(yu)**2+1e-10
            worst=max(worst,float(np.linalg.norm(x2)**2));cases+=1
    return cases,worst

def varying_static_records():
    rng=np.random.default_rng(832);row_cases=trace_cases=0;worst=0.
    for n in (3,4,5):
      for _ in range(7):
        U=random_unitary(n,rng);Q=np.kron(U,U.conj());ext=[(i,j) for i in range(n) for j in range(n) if i!=j];ep=[i*n+j for i,j in ext];diag=[i*n+i for i in range(n)];R=len(ext);E={p:k for k,p in enumerate(ext)}
        Pdiag=ortho_centered_diag(n);A=Pdiag.conj().T@Q[np.ix_(diag,diag)]@Pdiag;B=Pdiag.conj().T@Q[np.ix_(diag,ep)];C=Q[np.ix_(ep,diag)]@Pdiag;D=Q[np.ix_(ep,ep)];S=D+C@np.linalg.solve(np.eye(n-1)-A,B);W=np.kron(S,S)
        sig=[rng.permutation(n) for _ in range(3)];perm=[[E[(s[i],s[j])] for i,j in ext] for s in sig]
        Hs=[];Gs=[]
        for a,b,s0,s1 in zip(perm,perm[1:],sig,sig[1:]):
            H=S*S[np.ix_(b,a)];Hd=D*D[np.ix_(b,a)];T=U*U[np.ix_(s1,s0)];G=np.kron(T,T.conj());Gc=G[np.ix_(ep,ep)]
            assert np.max(abs(Hd-Gc))<1e-12
            er=max(np.max(np.linalg.norm(S-D,axis=0)),np.max(np.linalg.norm(S-D,axis=1)))
            assert norm(H-Hd)<=2*er+1e-10
            idx0=[i*R+a[i] for i in range(R)];idx1=[i*R+b[i] for i in range(R)];assert np.max(abs(H-W[np.ix_(idx1,idx0)]))<1e-12
            Hs.append(Hd);Gs.append(G);row_cases+=1
        for _ in range(4):
            x=rng.normal(size=R)+1j*rng.normal(size=R);x/=np.linalg.norm(x);full=np.zeros(n*n,dtype=complex);full[ep]=x
            Gx=Gs[0]@full;tail=np.linalg.norm(Gx[diag]);G2=np.linalg.norm(Gs[1]@Gx);H2=np.linalg.norm(Hs[1]@Hs[0]@x)
            assert H2<=G2+tail+1e-10
        for d in (1,2):
            # Different graph permutation in every column, arbitrary seams.
            Ps=[];sw=np.arange(R*R).reshape(R,R).T.reshape(-1)
            for perms in perm[:d]:
                idx=[i*R+perms[i] for i in range(R)];Pgraph=np.zeros((R*R,R*R),dtype=complex);Pgraph[idx,idx]=1;Ps.append(Pgraph)
            folded=np.eye(R*R,dtype=complex)
            for Pgraph in Ps:folded=Pgraph@W@folded
            for r1,r2 in ((0,0),(1,2),(2,0)):
                left=np.linalg.matrix_power(S,r2);right=np.linalg.matrix_power(S,r1);direct=0j
                for ws in product(range(R),repeat=d):
                    M=np.eye(R,dtype=complex);Mp=np.eye(R,dtype=complex)
                    for h,p in enumerate(ws):
                        M2=np.zeros_like(M);M2[p,:]=(S@M)[p,:];M=M2
                        p2=perm[h][p];M2=np.zeros_like(Mp);M2[p2,:]=(S@Mp)[p2,:];Mp=M2
                    direct+=np.trace(left@M@right@Mp)
                mat=np.kron(left,right)@folded;folded_trace=np.trace(mat[sw,:]);err=abs(direct-folded_trace)
                assert err<1e-9*(1+abs(direct));worst=max(worst,float(err));trace_cases+=1
    return row_cases,trace_cases,worst

if __name__=='__main__':
    print(json.dumps({'varying_graph_triples':triple_controls(),'varying_static_transfer_and_record_traces':varying_static_records(),'status':'PASS'},sort_keys=True))
