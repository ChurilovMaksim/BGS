#!/usr/bin/env python3
"""Finite assignment, clock, and analytic product-derivative checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import itertools
import json
import math
import random

import numpy as np
from scipy.optimize import linear_sum_assignment


def gaps(a,n):
    return [b-c for c,b in zip(a,a[1:]+[a[0]+n])]


def matrix(a,m):
    n=len(a)
    out=np.zeros((n,n),dtype=np.complex128)
    for i in range(n):
        for j in range(n):
            if i==j:
                continue
            x=float((a[i]-a[j])%n/n)
            z=np.exp(2j*np.pi*x)
            out[i,j]=(1-z**m)/(m*(1-z))
    return out


def assignment_check(a,rng):
    a=sorted(a)
    n=len(a)
    H=float(sum((max(F(0),d-1) for d in gaps(a,n)),F(0))/n)
    count=0
    for q in (1,3):
        for j in sorted(set((0,1,-1,q*n//2,-(q*n//2)))):
            m=q*n+j
            W=matrix(a,m)
            for power in (1,2):
                C=np.abs(W)**power
                ii,jj=linear_sum_assignment(C,maximize=True)
                opt=float(C[ii,jj].sum()/n)
                if n<=7:
                    brute=max(sum(C[i,p[i]] for i in range(n))/n
                              for p in itertools.permutations(range(n)))
                    assert abs(brute-opt)<1e-10
                X=np.zeros_like(W)
                X[ii,jj]=1
                S=np.linalg.svd(W*X,compute_uv=False)
                assert abs(float((S**power).sum()/n)-opt)<1e-10
                if power==1:
                    if m==n:
                        assert opt+1e-10>=2*H/math.pi
                    bound=0 if H==0 else 4*H+12*math.pi*H*math.log(2*math.e/H)
                    assert opt<=bound+math.pi*abs(j)/(q*n)+1e-9
                for _ in range(2):
                    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                    A=A/np.linalg.norm(A,2)
                    S=np.linalg.svd(W*A,compute_uv=False)
                    assert float((S**power).sum()/n)<=opt+1e-9
                    B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                    B=B/np.linalg.norm(B,2)
                    P=np.abs(A*B.T)
                    assert P.sum(axis=0).max()<=1+1e-10
                    assert P.sum(axis=1).max()<=1+1e-10
                    diff=1-P.sum(axis=1)
                    dcol=1-P.sum(axis=0)
                    fill=np.outer(diff,dcol)/diff.sum()
                    D=P+fill
                    assert np.allclose(D.sum(axis=0),1) and np.allclose(D.sum(axis=1),1)
                    if power==1:
                        assert abs(np.trace(B@(W*A)))/n<=opt+1e-9
                count+=1
    return count


def hessian_check(a,rng,m):
    n=len(a)
    U=np.diag(np.exp(2j*np.pi*np.array([float(x/n) for x in a])))
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=(X+X.conj().T)/2
    A=A/np.linalg.norm(A,2)
    A0=np.diag(np.diag(A))
    D=1j*n*A@U
    DD=-n*n*A@A@U
    P=np.eye(n,dtype=np.complex128)
    DP=np.zeros_like(P)
    DDP=np.zeros_like(P)
    for _ in range(m):
        DDP,DP,P=DDP@U+2*DP@D+P@DD,DP@U+P@D,P@U
    W=matrix(a,m)
    L=A0+W*A
    assert np.allclose(DP@P.conj().T/(1j*n*m),L,rtol=1e-9,atol=1e-9)
    lhs=-np.trace(DDP)/(n**3*m*m)
    rhs=np.trace(A@L@P)/n
    assert abs(lhs-rhs)<1e-9
    diag=np.trace(A0@A0@P)/n
    opt=np.abs(W)[linear_sum_assignment(np.abs(W),maximize=True)].sum()/n
    assert abs(lhs-diag)<=opt+1e-10
    Lnext=matrix(a,m+1)*A
    Loff=W*A
    assert np.allclose((m+1)*Lnext-m*Loff,P@(A-A0)@P.conj().T)
    sq=lambda B: np.linalg.norm(B,'fro')**2/n
    assert m*m*sq(Loff)+(m+1)**2*sq(Lnext)>=.5*sq(A-A0)-1e-9


def main():
    rr=random.Random(778761)
    rng=np.random.default_rng(778761)
    arrays=assignments=hessians=0
    for n in (3,5,7,9,17,41):
        cases=[[F(i) for i in range(n)],
               [F(i,1000) for i in range(n)],
               [(F(i)+F((-1)**i,100))%n for i in range(n)]]
        for _ in range(6):
            cases.append([F(k,40) for k in rr.sample(range(n*40),n)])
            cases.append([(F(i)+F(rr.randrange(-9,10),40))%n for i in range(n)])
        for a in cases:
            assert len(set(a))==n
            assignments+=assignment_check(a,rng)
            arrays+=1
            if n<=9:
                for m in (1,n,n+1,3*n):
                    hessian_check(a,rng,m)
                    hessians+=1
    print(json.dumps({"simple_rational_ring_arrays":arrays,
                      "assignment_power_checks":assignments,
                      "direct_product_hessian_and_adjacent_checks":hessians,
                      "scope":"finite arithmetic geometry/assignment/derivative identities; no native asymptotic inference"},
                      sort_keys=True))

if __name__=="__main__":
    main()
