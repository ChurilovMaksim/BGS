#!/usr/bin/env python3
"""Finite exact affine-gauge dual, complex mixed compressed calendar and zero-run checks.
Not an asymptotic native field replay. Tiny dimensions are explicit synthetic comparators.
"""
import sys
if not __debug__:
    raise SystemExit('optimized mode refused')
import itertools as it
import numpy as np
import scipy.linalg as la


def check(c,msg):
    if not c:raise RuntimeError(msg)

def matpow(C,k,n):
    A=np.eye(2,dtype=int)
    for _ in range(k):A=A@C % n
    return A

def dual_calendar(n,lengths,eta):
    C=np.array([[3,4],[2,3]],dtype=int);v=np.array([1,0],dtype=int)
    L=len(lengths); lam=[None]*L;lam[-1]=np.array(eta[-1]);
    for i in range(L-2,-1,-1):lam[i]=(np.array(eta[i])+matpow(C,lengths[i+1],n).T@lam[i+1])%n
    cal=[]
    for ell,laa in zip(lengths,lam):cal.extend(int(laa@matpow(C,s,n)@v%n) for s in reversed(range(ell)))
    return tuple(cal),lam

def explicit_cal(n,lengths,eta):
    C=np.array([[3,4],[2,3]],dtype=int);v=np.array([1,0],dtype=int);ends=np.cumsum(lengths);M=sum(lengths)
    return tuple(sum(int(np.array(e)@matpow(C,int(t-j-1),n)@v) for t,e in zip(ends,eta) if t>j)%n for j in range(M))

def exact_dual_checks():
    counters=0;tri=0
    for n in (3,5,9,15,41):
        for lengths in [(2,3),(3,2),(4,5,2),(2,), (9,3,7)]:
            rng=np.random.default_rng(n+sum(lengths));vectors=list(it.product(range(n),repeat=2))
            if n==3 and len(lengths)<=2:choices=it.product(vectors,repeat=len(lengths))
            else:choices=(tuple(tuple(v) for v in rng.integers(0,n,(len(lengths),2))) for _ in range(90))
            for eta in choices:
                c,lam=dual_calendar(n,lengths,eta);check(c==explicit_cal(n,lengths,eta),'triangular exact dual');tri+=1
                k=0
                for l,laa in zip(lengths,lam):
                    segment=c[k:k+l];k+=l
                    if np.any(laa):check(sum(x!=0 for x in segment)>=l//2 and all(a or b for a,b in zip(segment,segment[1:])),'nonzero dual support')
                    else:check(not any(segment),'zero dual calendar')
                    counters+=1
    return tri,counters

def conditional_complex():
    n=3; C=np.array([[3,4],[2,3]],dtype=int);v=np.array([1,0]);rng=np.random.default_rng(20261228)
    U=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    D=np.array([[0,.3+.2j,0],[.3-.2j,0,.7j],[0,-.7j,0]])
    eps=.13;za=.2+.8j;zb=-.6+.1j;V=U@la.expm(1j*eps*za*D);W=U@la.expm(1j*eps*zb*D)
    Z=np.exp(2j*np.pi*np.arange(n)/n);R=np.kron(V,W.conj());charges=np.array([(i-j)%n for i in range(n) for j in range(n)])
    proj=[np.diag((charges==k).astype(float)) for k in range(n)]
    count=0; maxerr=0.
    for lengths,anchors in [((2,2),((1,2),(0,0))),((3,2),((1,1),(0,0))),((4,),((0,0),))]:
        ends=np.cumsum(lengths);m=sum(lengths);vals=[]
        for marks in it.product(range(n),repeat=m):
            a=np.zeros(2,dtype=int);k=0;valid=True;A=np.eye(n,dtype=complex);B=A.copy()
            for t,b in enumerate(marks,1):
                a=(C@a+b*v)%n;A=np.diag(Z**b)@V@A;B=np.diag(Z**b)@W@B
                if t==ends[k]:
                    if tuple(a)!=anchors[k]:valid=False;break
                    k+=1
            if valid:vals.append(np.trace(A)*np.trace(B).conjugate())
        check(len(vals)==n**(m-2*len(lengths)),'exact closure cardinality')
        mean=sum(vals)/len(vals);expanded=0j
        for eta in it.product(it.product(range(n),repeat=2),repeat=len(lengths)):
            h,_=dual_calendar(n,lengths,eta)
            coeff=np.exp(-2j*np.pi*sum(np.dot(a,e) for a,e in zip(anchors,eta))/n)
            A=np.eye(n*n,dtype=complex)
            for label in h:A=proj[-label%n]@R@A
            expanded+=coeff*np.trace(A)
        err=abs(mean-expanded);maxerr=max(maxerr,err);check(err<1e-10,'actual complex conditioned tensor Fourier expansion');count+=1
    return count,maxerr

if __name__=='__main__':
    t,c=exact_dual_checks();p,e=conditional_complex()
    print(f'PASS {t} exact triangular-dual cases, {c} interval nonzero support checks, {p} independent conditional complex tensor sums; max residual {e:.3g}')
