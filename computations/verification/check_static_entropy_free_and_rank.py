if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Finite controls for actual-form static slice/rare-label rank and bit unions.
Generic finite matrices test the algebra; analytic native pmax inputs are separate.
"""
from itertools import product, combinations
from math import prod
import numpy as np
rng=np.random.default_rng(20261230)


def static(n):
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));Q=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    D=Q[np.ix_(ext,ext)];A=E.conj().T@Q@E;B=(E.conj().T@Q)[:,ext];C=(Q@E)[ext,:]
    S=D+C@np.linalg.solve(np.eye(n-1)-A,B);assert np.linalg.norm(S.conj().T@S-np.eye(len(D)))<1e-10
    return U,S,D,[(p//n,p%n) for p in ext]


def canonical_part(seq):
    d={};out=[]
    for i,x in enumerate(seq):d.setdefault(x,[]).append(i)
    return tuple(tuple(v) for v in d.values())


def partitions_of_tuples(labs,r):
    seq=[sum((labs[i] for i in q),()) for q in product(range(len(labs)),repeat=r)]
    pats=[canonical_part(x) for x in seq]
    return seq,pats


def rank_controls():
    count=0;worst=0.
    for n in (4,5,6):
        U,S,D,labs=static(n);p=abs(U).max()**2;delta=max(np.linalg.norm(S-D,axis=0).max(),np.linalg.norm(S-D,axis=1).max());cap=2*p+2*delta**2
        for which in (0,1):
            for i in range(n):
                idx=[a for a,pa in enumerate(labs) if pa[which]==i]
                assert np.max(np.sum(abs(S[:,idx])**2,axis=1))<=cap+1e-12
                assert np.max(np.sum(abs(S[idx,:])**2,axis=0))<=cap+1e-12
        V=np.kron(S,S);seq,pats=partitions_of_tuples(labs,2);E=np.array([len(set(x))==4 for x in seq]);V2=abs(V)**2
        kappa=max(np.max(V2[:,~E].sum(axis=1)),np.max(V2[~E,:].sum(axis=0)))
        assert kappa<=4*cap+1e-12
        for pi in set(pats):
            G=np.array([x==pi for x in pats]);M=int(G.sum());A=V[np.ix_(G,E)];B=V[np.ix_(E,G)];AA=A@A.conj().T;BB=B.conj().T@B
            D1=np.eye(M)-AA;D2=np.eye(M)-BB
            t1=np.trace(D1).real;t2=np.trace(D2).real;mix=np.trace(AA@BB).real
            assert -1e-10<=t1<=kappa*M+1e-10 and -1e-10<=t2<=kappa*M+1e-10
            assert np.trace(D1@D2).real>=-1e-10
            direct=np.sum(abs(B@A)**2)
            assert abs(direct-mix)<1e-8 and direct>=(1-2*kappa)*M-1e-8
            if kappa:worst=max(worst,max(t1,t2)/(M*kappa))
            count+=1
    # Exact coordinate-permutation survivor intersection counts at actual exterior dimensions.
    dims=0
    for n in (10,15,20,25):
        for r in (2,):
            labs=[(i,j) for i in range(n) for j in range(n) if i!=j];L=len(labs);D=L**r
            mask=np.array([len({*a,*b})==4 for a,b in product(labs,repeat=2)])
            assert mask.sum()==prod(range(n-2*r+1,n+1));codim=D-int(mask.sum());assert codim*n<=2*r*(r-1)*D
            perm=rng.permutation(D);alive=mask.copy();now=np.arange(D)
            for d in range(1,n//(2*r*(r-1))):
                now=perm[now];alive &= mask[now]
                assert int(alive.sum())>=D-(d+1)*codim;dims+=1
    # Unit norm exact survivor on abstract dense unitary, not only permutations.
    U,_=np.linalg.qr(rng.normal(size=(20,20))+1j*rng.normal(size=(20,20)));M=np.eye(20);bad=M[-2:,:];E=M[:18,:];stack=np.vstack([bad@np.linalg.matrix_power(U,j) for j in range(4)])
    _,sig,vh=np.linalg.svd(stack);x=vh[-1,:].conj();assert np.linalg.norm(stack@x)<1e-12
    A=E.T@E;assert abs(np.linalg.norm(np.linalg.matrix_power(A@U@A,3)@x)-1)<1e-12
    print('finite birth/death rank/HS cases:',count,'; trace-defect bound ratio:',worst,'; exact all-distinct intersection counts:',dims)


def relink(a,b):
    return any(len(A)>1 and len(B)>1 and A!=B and set(A)&set(B) for A in a for B in b)


def lossy(a,b):
    return relink(a,b) or any(len(A)>=3 and A in b for A in a)


def bit_controls():
    count=chron=0
    for n,r in ((3,2),(4,2),(3,3)):
        _,S,_,labs=static(n);seq,pats=partitions_of_tuples(labs,r);D=len(pats);V=S.copy()
        for _ in range(r-1):V=np.kron(V,S)
        idx={pi:np.array([j for j,x in enumerate(pats) if x==pi]) for pi in set(pats)}
        for predicate in (relink,lossy):
            mask=np.array([[predicate(a,b) for a in pats] for b in pats]);B=mask*V;C=(~mask)*V
            assert np.array_equal(B+C,V)
            delta=np.linalg.norm(B,2);assert np.linalg.norm(C,2)<=1+delta+1e-12
            # Independent block-calendar enumeration, only consecutive compatible projections.
            if r==2:
                for bits in product((0,1),repeat=2):
                    out=np.zeros_like(V)
                    for p0,p1,p2 in product(idx,repeat=3):
                        if predicate(p0,p1)!=bool(bits[0]) or predicate(p1,p2)!=bool(bits[1]):continue
                        i0,i1,i2=idx[p0],idx[p1],idx[p2]
                        out[np.ix_(i2,i0)]+=V[np.ix_(i2,i1)]@V[np.ix_(i1,i0)]
                    target=(B if bits[1] else C)@(B if bits[0] else C)
                    assert np.max(abs(out-target))<1e-12;count+=1
        if (n,r)==(3,2):
            B=np.array([[relink(a,b) for a in pats] for b in pats])*V;C=V-B
            R=len(S);perm=np.zeros((R*R,R*R))
            for a,b in product(range(R),repeat=2):perm[b*R+a,a*R+b]=1
            F=np.kron(np.linalg.matrix_power(S,2),S)
            # Three folded columns, direct r=2 one-copy chronological block traces.
            records={w:None for w in product(range(R),repeat=3)}
            for w in records:
                A=np.eye(R,dtype=complex)
                for j in w:
                    temp=S@A;A=np.zeros_like(A);A[j]=temp[j]
                records[w]=A
            brute={bits:0j for bits in product((0,1),repeat=2)}
            for a,b in product(records,repeat=2):
                ps=[pats[a[h]*R+b[h]] for h in range(3)];bits=tuple(int(relink(ps[h],ps[h+1])) for h in range(2));brute[bits]+=np.trace(S@records[b]@np.linalg.matrix_power(S,2)@records[a])
            for bits,v in brute.items():
                obs=np.trace(perm@F@(B if bits[1] else C)@(B if bits[0] else C)@V)
                assert abs(obs-v)<1e-10;chron+=1
            # Signed inclusion-exclusion for persistent same-sign pair union on L columns.
            good=[np.array([x[i]==x[j] for x in seq]) for i,j in [(0,2),(1,3)]]
            for L in (1,2,3,4):
                def op(G):return np.linalg.matrix_power(G[:,None]*V,L)
                Y=op(good[0])+op(good[1])-op(good[0]&good[1])
                # Independent DP tracks surviving equalities, intersected at each column.
                code=good[0].astype(int)+2*good[1].astype(int);dp={3:np.eye(D,dtype=complex)}
                for _ in range(L):
                    nxt={}
                    for k,A in dp.items():
                        VA=V@A
                        for c in range(4):
                            kk=k&c;W=(code==c)[:,None]*VA
                            nxt[kk]=nxt.get(kk,np.zeros_like(V))+W
                    dp=nxt
                assert np.max(abs(Y-sum(v for k,v in dp.items() if k)))<1e-12
                assert np.max(abs(np.linalg.matrix_power(V,L)-Y-dp[0]))<1e-12;chron+=1
    print('complete exact relink/higher bit products via hidden calendars:',count,'; one-copy folded bit and log-window inclusion-exclusion:',chron)

rank_controls();bit_controls()
