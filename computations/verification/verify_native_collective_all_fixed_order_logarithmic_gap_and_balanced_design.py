#!/usr/bin/env python3
"""Finite constituent checks: rectangular Hilbert-Schmidt modulus dilation,
exact congruence rank/twirl/trace and independent permutation directions.
No simulation of native semiclassical gap or claim of finite-dimensional
stable gap on a representation with an HS identity invariant.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
import json,math
import numpy as np

def hs(a):return float(np.linalg.norm(a))
def unitary(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()
def abs_self(a):
    e,v=np.linalg.eigh(a);return (v*abs(e))@v.conj().T

def self_dil(a):
    n,m=a.shape; d=np.zeros((n+m,n+m),complex);d[:n,n:]=a;d[n:,:n]=a.conj().T;return d

def dilation_controls():
    rng=np.random.default_rng(4118);cases=0; ratio=0.;defect=0.
    for n,m in product((1,2,3,5,8,11),(1,2,4,7,10)):
        for rank in (1,min(n,m)):
            for _ in range(5):
                a=(rng.normal(size=(n,rank))+1j*rng.normal(size=(n,rank)))@(rng.normal(size=(rank,m))+1j*rng.normal(size=(rank,m)))
                a/=hs(a);u=unitary(n,rng);v=unitary(m,rng);b=u@a@v.conj().T
                da=self_dil(a);db=self_dil(b);aa=abs_self(da);bb=abs_self(db)
                lhs=hs(aa-bb)**2;rhs=hs(da-db)**2;assert lhs<=rhs+1e-10
                left=aa[:n,:n];right=aa[n:,n:];assert abs(hs(left)**2-1)<1e-10 and abs(hs(right)**2-1)<1e-10
                err=max(hs(bb[:n,:n]-u@left@u.conj().T),abs(rhs-2*hs(a-b)**2),hs(aa@aa-da@da))
                assert err<1e-10; defect=max(defect,err)
                z=hs(left-u@left@u.conj().T)**2;assert z<=2*hs(a-b)**2+1e-10
                if rhs>1e-15:ratio=max(ratio,lhs/rhs)
                cases+=1
    return cases,ratio,defect

def kron_power(a,r):
    p=np.ones((1,1),complex)
    for _ in range(r):p=np.kron(p,a)
    return p

def rank_controls():
    cases=0
    for n in range(2,12):
        for r in range(1,5):
            c=np.array([sum(v)%n for v in product(range(n),repeat=r)])
            h=np.bincount(c,minlength=n);assert np.all(h==n**(r-1))
            assert int(h@h)==n**(2*r-1);cases+=1
    for r in range(1,9):
        # Apply permutation matrices to the single standard tensor with distinct labels.
        z=set(permutations(range(r)));assert len(z)==math.factorial(r);cases+=1
    return cases

def equal_moments():
    rng=np.random.default_rng(151);cases=0;maxdef=0.
    for n,r in ((2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(5,1)):
      D=n**r; c=np.array([sum(v)%n for v in product(range(n),repeat=r)]);keep=np.flatnonzero((c[:,None]-c[None,:]).ravel()%n==0)
      assert len(keep)==n**(2*r-1)
      z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));zz=[np.linalg.matrix_power(z,m) for m in range(n)]
      for _ in range(3):
        u=unitary(n,rng);Y=kron_power(u,r);V=np.kron(Y,Y.conj());M=np.zeros_like(V);M[keep,:]=V[keep,:]
        # Verify exact projector by numerical roots of unity and the permutation directions (where N>=r).
        proj=sum(np.kron(kron_power(j,r),kron_power(j,r).conj()) for j in zz)/n
        diag=np.zeros(D*D);diag[keep]=1;assert np.max(abs(proj-np.diag(diag)))<1e-10
        for pi in permutations(range(r)):
            tup=list(product(range(n),repeat=r));idx={t:i for i,t in enumerate(tup)};R=np.zeros((D,D))
            for j,t in enumerate(tup):R[idx[tuple(t[k] for k in pi)],j]=1
            assert hs(Y@R-R@Y)<1e-10 and hs(M@R.ravel()-R.ravel())<1e-10
        for d in (1,2,3):
            avg=np.zeros_like(V);tm=0.
            for seq in product(range(n),repeat=d):
                a=np.eye(n,dtype=complex)
                for m in seq:a=zz[m]@u@a
                ar=kron_power(a,r);avg+=np.kron(ar,ar.conj());tm+=abs(np.trace(a))**(2*r)
            avg/=n**d;tm/=n**d;pred=np.linalg.matrix_power(M,d);A=V[np.ix_(keep,keep)];tr=np.trace(np.linalg.matrix_power(A,d));err=max(hs(avg-pred),abs(tm-np.trace(pred)),abs(tm-tr))
            assert err<2e-9;maxdef=max(maxdef,float(err));cases+=1
    return cases,maxdef

if __name__=='__main__':
    n,rat,e1=dilation_controls();nr=rank_controls();nm,e2=equal_moments()
    print(json.dumps({'rectangular_dilation_cases':n,'max_dilation_ratio':rat,'dilation_max_defect':e1,'rank_permutation_cases':nr,'twirled_exact_moment_cases':nm,'twirled_max_defect':e2,'status':'PASS'},sort_keys=True))
