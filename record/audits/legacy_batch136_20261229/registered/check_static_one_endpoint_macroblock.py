if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Finite generic static scattering checks: endpoint slices, free legs in a
one-endpoint microscopic graph, exact folded words and signed Möbius masks.
Native uniform asymptotic graph gap is analytic in the companion proof.
"""
from itertools import product, permutations
from math import factorial, prod
import numpy as np
rng=np.random.default_rng(20261230)


def static(n):
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));Q=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    D=Q[np.ix_(ext,ext)];A=E.conj().T@Q@E;B=(E.conj().T@Q)[:,ext];C=(Q@E)[ext,:];R=np.linalg.inv(np.eye(n-1)-A);S=D+C@R@B
    assert np.linalg.norm(S.conj().T@S-np.eye(len(D)))<1e-10
    return U,S,D,[(p//n,p%n) for p in ext],B,C,R


def instrs(S,labs,n,eps,d):
    R=len(S);P=[np.diag([int(a[eps]==j) for a in labs]) for j in range(n)];out={}
    for w in product(range(n),repeat=d):
        A=np.eye(R,dtype=complex)
        for i in w:A=P[i]@S@A
        out[w]=A
    return P,out


def graph_index(labs,n,eps,chi):
    R=len(labs);where={x:a for a,x in enumerate(labs)};out=[];trip=[]
    for i,j,k in product(range(n),repeat=3):
        if i==j or chi[i]==k:continue
        a=(i,j) if eps==0 else (j,i);b=(chi[i],k) if eps==0 else (k,chi[i])
        out.append(where[a]*R+where[b]);trip.append((i,j,k))
    return out,trip


def finite_slices_graphs():
    slices=instrument=graphs=folds=0
    for n in (3,4):
        U,S,D,labs,B,C,R=static(n);p=abs(U).max()**2;delta=S-D;dim=len(S);V=np.kron(S,S);L=np.kron(D,D);std=np.sqrt(p)*np.linalg.norm(R,2)
        ims=list(permutations(range(n)))
        for eps in (0,1):
            fi=[np.array([a for a,pa in enumerate(labs) if pa[eps]==i]) for i in range(n)]
            cap=0
            for i,I in enumerate(fi):
                assert np.linalg.norm(C[I,:],2)<=np.sqrt(p)+1e-12 and np.linalg.norm(B[:,I],2)<=np.sqrt(p)+1e-12
                assert np.linalg.norm(delta[I,:],2)<=std+1e-12 and np.linalg.norm(delta[:,I],2)<=std+1e-12
                for j,J in enumerate(fi):
                    assert np.linalg.norm(D[np.ix_(I,J)],2)<=abs(U[i,j])+1e-12
                    cap=max(cap,np.linalg.norm(S[np.ix_(I,J)],2));slices+=1
            for d in (1,2,3):
                P,W=instrs(S,labs,n,eps,d);iden=np.eye(dim)
                assert np.max(abs(sum(A.conj().T@A for A in W.values())-iden))<1e-10
                assert np.max(abs(sum(A@A.conj().T for A in W.values())-iden))<1e-10
                assert np.max(abs(sum(W.values())-np.linalg.matrix_power(S,d)))<1e-10
                assert max(np.linalg.norm(A,2) for A in W.values())<=cap**(d-1)+1e-12;instrument+=1
                chis=[ims[int(rng.integers(len(ims)))] for _ in range(d)];fold=sum((np.kron(A,W[tuple(chis[h][w[h]] for h in range(d))]) for w,A in W.items()),np.zeros_like(V));G=np.eye(dim*dim,dtype=complex)
                for ch in chis:
                    idx,_=graph_index(labs,n,eps,ch);mask=np.zeros(dim*dim,bool);mask[idx]=1
                    G=V@G;G[~mask,:]=0
                assert np.max(abs(fold-G))<1e-10;folds+=1
            for _ in range(20):
                a=ims[int(rng.integers(len(ims)))];b=ims[int(rng.integers(len(ims)))];xi,x=graph_index(labs,n,eps,a);yi,y=graph_index(labs,n,eps,b)
                T=U*U[np.ix_(b,a)];free=U.conj() if eps==0 else U;T=T if eps==0 else T.conj()
                expected=np.array([[T[i,l]*free[j,m]*free[k,o] for l,m,o in x] for i,j,k in y]);actual=L[np.ix_(yi,xi)]
                assert np.max(abs(expected-actual))<1e-12
                err=V[np.ix_(yi,xi)]-actual
                assert np.linalg.norm(err,2)<=2*std+1e-12;graphs+=1
    return slices,instrument,graphs,folds


def partitions(n):
    if n==0:yield ()
    else:
        for p in partitions(n-1):
            yield p+((n-1,),)
            for i in range(len(p)):yield p[:i]+(p[i]+(n-1,),)+p[i+1:]


def stats(pi,signs):
    E=sum(max(0,len(B)-2) for B in pi);b=sum(len(B)==2 and signs[B[0]]==signs[B[1]] for B in pi)
    R=sum(sum(max(0,sum(signs[i]==s for i in B)-1) for s in (0,1)) for B in pi)
    return E,b,R


def mono_controls():
    count=0
    for k in range(2,7):
        ps=list(partitions(k))
        for sign in product((0,1),repeat=k):
            vals=[stats(pi,sign) for pi in ps]
            for i,p in enumerate(ps):
                E,b,R=vals[i];assert R<=b+2*E
                for j,q in enumerate(ps):
                    if len(q)>=len(p):continue
                    if all(any(set(B)<=set(C) for C in q) for B in p):
                        assert R<=vals[j][2];count+=1
    return count


def raw_distinct_ie():
    n=3;d=2;k=3;U,S,D,labs,B,C,R=static(n);signs=(0,0,1);records=[]
    for e in signs:records.append(instrs(S,labs,n,e,d)[1])
    words=list(records[0]);cases=0
    for chis in [((1,2,0),(0,1,2)),((0,2,1),(0,1,2)),((0,1,2),(0,1,2))]:
        rows=[]
        for a,b,c in product(words,repeat=3):
            if b!=tuple(chis[h][a[h]] for h in range(d)):continue
            v=np.trace(records[2][c]@S@records[1][b]@records[0][a]);rows.append(((a,b,c),v))
        direct=sum(v for w,v in rows if len(set(w))==k)
        diff=0j
        for pi in partitions(k):
            term=sum(v for w,v in rows if all(len({w[j] for j in B})==1 for B in pi));mu=prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in pi);diff+=mu*term
        assert abs(diff-direct)<1e-10;cases+=1
    return cases

print('one-endpoint slice, full-instrument completeness, free-leg graph comparison and time-varying folds:',finite_slices_graphs())
print('exact mixed-sign repeat statistic coarsening/threshold checks:',mono_controls())
print('actual-form raw distinct endpoint IE, fixed/free relation subsets and unequal seams:',raw_distinct_ie())
