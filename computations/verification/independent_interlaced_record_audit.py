#!/usr/bin/env python3
"""Independent exact finite test of interlaced class folding; no asymptotic-gap claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import defaultdict
from math import factorial
import numpy as np
import json
def main():
    N=3; H=N*N
    A=(3*np.eye(N,dtype=np.int64)-2*np.ones((N,N),dtype=np.int64))[[1,2,0],:]
    assert np.array_equal(A@A.T,9*np.eye(N,dtype=np.int64))
    Q=np.kron(A,A); chars=np.array([(a-b)%N for a,b in product(range(N),repeat=2)])
    P=[np.diag((chars==c).astype(np.int64)) for c in range(N)]
    u=np.eye(N,dtype=np.int64).ravel(); J0=np.outer(u,u); J1=N*np.eye(H,dtype=np.int64)-J0

    def parts(k):
        if k==0:yield ();return
        for p in parts(k-1):
            yield p+((k-1,),)
            for i in range(len(p)):yield p[:i]+(p[i]+(k-1,),)+p[i+1:]

    def refine(pi,rho):return all(any(set(B)<=set(C) for C in rho) for B in pi)
    def mu(pi,rho):
        if not refine(pi,rho):return 0
        v=1
        for C in rho:
            t=sum(set(B)<=set(C) for B in pi);v*=(-1)**(t-1)*factorial(t-1)
        return v

    def eqpart(ws):
        dic={}
        for i,w in enumerate(ws):dic.setdefault(w,[]).append(i)
        return tuple(tuple(x) for x in dic.values())

    def kron_all(Ms):
        X=np.array([[1]],dtype=np.int64)
        for Y in Ms:X=np.kron(X,Y)
        return X

    def seam_trace(MBs,blocks,L,right=False):
        # Original chronology including terminal factor L; class tensors may cross.
        k=sum(map(len,blocks)); total=0
        for x in product(range(H),repeat=k+1):
            pred=(x[-1],)+x[:-1] if not right else x[1:]+x[:1]
            v=int(L[pred[-1],x[-1]])
            if not v:continue
            for B,M in zip(blocks,MBs):
                i=j=0
                for b in B:i=H*i+pred[b];j=H*j+x[b]
                v*=int(M[i,j])
                if not v:break
            total+=v
        return total

    def native_records(k,d,b):
        alphabet=list(product(range(N),repeat=d)); B=[]
        for i in range(k):
            D={}
            for w in alphabet:
                W=np.eye(H,dtype=np.int64)
                for j in range(d):W=W@P[-(w[j]+b[i][j])%N]@Q
                D[w]=W
            B.append(D)
        return alphabet,B

    def fold(Bs,alphabet,pi,L,flags=None,right=False):
        if flags is not None:
            B=[{w:X@(J1 if flags[i] else J0) for w,X in D.items()} for i,D in enumerate(Bs)]
            L=L@(J1 if flags[-1] else J0)
        else:B=Bs
        MB=[sum((kron_all([B[i][w] for i in C]) for w in alphabet)) for C in pi]
        return seam_trace(MB,pi,L,right)

    mobius=0;fold_count=0;sectors=0;inverse_witness=False;case_count=0
    for k in range(1,8):
        pp=list(parts(k)); assert len(set(pp))==len(pp)
        for pi in pp:
            # Full exact sum of abs coefficients across coarsenings.
            ss=sum(abs(mu(pi,rho)) for rho in pp); assert ss==factorial(len(pi))
            J=lambda q:sum(len(B) for B in q if len(B)>=2)
            assert all(J(rho)>=J(pi) for rho in pp if refine(pi,rho))
            mobius+=1

    # Interlaced doubletons, arbitrary shifts, free nonzero remainder; then identity remainder.
    for d,r0,b in [(2,1,[(1,0),(2,1),(1,0),(2,1)]),(1,0,[(1,),(2,),(0,),(1,)])]:
        k=4;m=k*d+r0; alphabet,B=native_records(k,d,b);L=np.linalg.matrix_power(Q,r0)
        T=defaultdict(int)
        for ws in product(alphabet,repeat=k):
            V=np.eye(H,dtype=np.int64)
            for i,w in enumerate(ws):V=V@B[i][w]
            T[eqpart(ws)]+=int(np.trace(V@L))
        pp=list(parts(k)); S={pi:sum(z for rho,z in T.items() if refine(pi,rho)) for pi in pp}
        for pi in pp:
            assert sum(mu(pi,rho)*S[rho] for rho in pp)==T[pi]
            # All pair-only shapes, singleton/triple closures; avoid 9^4 dense tensor allocation.
            if max(map(len,pi))<=2:
                assert fold(B,alphabet,pi,L)==S[pi]
                fold_count+=1
        pi=((0,2),(1,3)); assert refine(pi,pi)
        assert fold(B,alphabet,pi,L)==S[pi]
        if fold(B,alphabet,pi,L,right=True)!=S[pi]:inverse_witness=True
        rho0=eqpart(tuple(tuple(-q%N for q in bb) for bb in b))
        # All mixed sectors vanish even with the extra L factor, including r0=0.
        outer=[]
        for flags in product([0,1],repeat=k+1):
            z=fold(B,alphabet,pi,L,flags)
            if sum(flags) not in (0,k+1):assert z==0,(flags,z)
            if sum(flags)==0:assert z==(9**m*N**(k+1) if refine(pi,rho0) else 0)
            outer.append(z);sectors+=1
        assert sum(outer)==N**(k+1)*S[pi]
        # Arbitrary exact partition test, support J>=2, genuine signed complex marked sum.
        marks={p:([1,-1,1j,-1j][j%4] if any(len(B)>1 for B in p) else 0) for j,p in enumerate(pp)}
        assert sum(marks[p]*T[p] for p in pp)==sum(marks[p]*sum(mu(p,rho)*S[rho] for rho in pp) for p in pp)
        case_count+=1
    # The orientation was already distinguished in independent_fold_audit.py;
    # if symmetric equality classes accidentally hide it here, do not claim new witness.
    print(json.dumps({'status':'PASS','partition_mobius_and_J_monotonicity':mobius,'exact_interlaced_fold_checks':fold_count,'mixed_sector_checks':sectors,'identity_and_nonzero_free_remainder_cases':case_count,'new_inverse_orientation_witness':inverse_witness},sort_keys=True))

if __name__ == "__main__":
    main()
