#!/usr/bin/env python3
"""Independent finite controls for growing-degree Bell/Casimir proof.
Floating fixtures only for finite sparse tensor identities; all weight/growth inequalities exact.
"""
import numpy as np
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction
from scipy import sparse
from math import gcd

# Highest weight Casimir formula: signed integer ordered weights with zero sum.
weight_checks=0; min_checks=[]
for N in range(2,9):
    minima=[]
    for a0 in combinations_with_replacement(range(-4,5),N):
        if sum(a0)!=0 or not any(a0):continue
        a=a0[::-1]
        pref=[sum(a[:k])for k in range(1,N)]
        assert min(pref)>=1
        lin=sum(x*(N+1-2*i)for i,x in enumerate(a,1))
        assert lin==2*sum(pref)
        cas=Fraction(sum(x*x for x in a)+lin,N)
        assert cas>=2
        minima.append(cas)
        weight_checks+=1
    assert min(minima)==2
    min_checks.append((N,len(minima),str(min(minima))))
print('HIGHEST-WEIGHTS:',weight_checks,'balanced weights; minima:',min_checks)

# Generate Bell pair insertion maps directly via coordinate index arrays;
# spectators are arbitrary tensor coordinates, not fixed product vectors.
tol=2e-10
proj_checks=0; bell_checks=0; cas_checks=0
for N,r in ((2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2)):
    nlegs=2*r; D=N**nlegs
    dphys=N**r
    coords=list(product(range(N),repeat=nlegs))
    ix={a:j for j,a in enumerate(coords)}
    I=sparse.eye(D,dtype=complex,format='csr')
    U=[]
    for a,b in product(range(N),repeat=2):
        W=np.zeros((N,N),complex)
        for k in range(N):
            W[(k+a)%N,k]=np.exp(2j*np.pi*b*k/N)
        U.append(W)
    def single(W,i):
        out=sparse.csr_matrix([[1+0j]])
        for j in range(nlegs):
            out=sparse.kron(out,sparse.csr_matrix(W)if j==i else sparse.eye(N,dtype=complex),format='csr')
        return out
    def swap(i,j):
        rr=[]
        for v in coords:
            w=list(v);w[j],w[i]=w[i],w[j];rr.append(ix[tuple(w)])
        return sparse.csr_matrix((np.ones(D),(rr,np.arange(D))),shape=(D,D))
    def insertion(W,i,j):
        other=[k for k in range(nlegs)if k not in(i,j)]
        R=[]; C=[]; V=[]
        for a,v in enumerate(product(range(N),repeat=len(other))):
            for x,y in product(range(N),repeat=2):
                if abs(W[x,y])==0:continue
                w=[0]*nlegs
                w[i]=x;w[j]=y
                for pos,num in zip(other,v):w[pos]=num
                R.append(ix[tuple(w)]);C.append(a);V.append(W[x,y]/np.sqrt(N))
        return sparse.csr_matrix((V,(R,C)),shape=(D,N**(nlegs-2)))
    def projector(K,i,j):
        E=sparse.hstack([insertion(U[k],i,j)for k in K],format='csr')
        return E@E.conjugate().T
    # Compare actual collective commutator square averaged over all Weyl labels
    # with exact same-side swap and zero-Bell form.
    direct=sparse.csr_matrix((D,D),dtype=complex)
    for W in U:
        C=sum((single(W,i)for i in range(r)),sparse.csr_matrix((D,D),dtype=complex))
        C-=sum((single(W.T,j)for j in range(r,nlegs)),sparse.csr_matrix((D,D),dtype=complex))
        direct+=C.conjugate().T@C/N**2
    zsum=sum((projector([0],i,j) for i in range(r)for j in range(r,nlegs)),sparse.csr_matrix((D,D),dtype=complex))
    ssum=sum((swap(i,j)for group in(range(r),range(r,nlegs))for i,j in combinations(group,2)),sparse.csr_matrix((D,D),dtype=complex))
    compare=2*r*I+2/N*ssum-2*zsum
    err=direct-compare
    maxerr=np.max(np.abs(err.data),initial=0)
    assert maxerr<tol
    # Finite minimum on orthogonal complement of kernel; numeric corroboration only.
    ee,Q=np.linalg.eigh(direct.toarray())
    nonzero=ee>1e-8
    assert abs(float(ee[nonzero].min())-2)<tol
    q=Q[:,nonzero]
    maxzero=np.linalg.eigvalsh(q.conj().T@(zsum@q)).max()
    assert maxzero<=r-1+r*(r-1)/N+tol
    cas_checks+=1
    if r>=2:
        # Exact cross-isometry norm 1/N (including all spectators).
        for v,u in product(range(N**2),repeat=2):
            E=insertion(U[v],0,r);F=insertion(U[u],0,r+1)
            B=E.conj().T@F
            assert np.max(np.abs((B.conj().T@B-sparse.eye(B.shape[1])/N**2).data),initial=0)<tol
            bell_checks+=1
        Ks=[tuple(range(k))for k in range(1,min(4,N**2)+1)]
        for K in Ks:
            Es=[sparse.hstack([insertion(U[v],0,j)for v in K],format='csr')for j in range(r,2*r)]
            cross=Es[0].conj().T@Es[1]
            op=np.linalg.svd(cross.toarray(),compute_uv=False).max()
            assert op<=len(K)/N+tol
            row=sparse.hstack(Es,format='csr')
            norm=np.linalg.eigvalsh((row@row.conj().T).toarray()).max()
            assert norm<=1+(r-1)*len(K)/N+tol
            proj_checks+=1
    print('TENSOR:',N,r,D,'Casimir max-entry error',maxerr,'kernel rank',sum(~nonzero),'zero-Bell max on complement',float(maxzero))
print('TENSOR CHECKS:',cas_checks,'Casimir identities/gaps;',bell_checks,'shared-slot isometry blocks;',proj_checks,'row-Gram shared-Bell bounds.')

# Growth exponents in terms of Y=N beta^2 r^2 at the precise open window.
checks=0
for q in range(1,33):
 for p in range(-q,q):
    gamma=Fraction(p,q)
    if gamma>=Fraction(1,8):continue
    for exponent in (gamma-1,3*gamma/2-Fraction(1,2),2*gamma-Fraction(1,4),gamma-Fraction(1,8),gamma-Fraction(1,4)):
        assert exponent<0
    checks+=1
print('GROWTH:',checks,'exact rational exponent checks of explicit six-term (geometric term automatic) budget.')
print('PASS: independent finite controls.')
# Multiscale Bell upgrade, rational envelope rho=0.835 > rho_*.
# Test geometric proof bound with safe uniform constant: C=17 sqrt(p)*(p/(p-1)+1) etc.
p=41
rho=Fraction(835,1000)
mvchecks=0
for n in range(1,121):
    N=p**n
    f=[None]+[min(rho,Fraction(17,p**(s//2)))for s in range(1,n+1)]+[Fraction(0)]
    a=[f[s]-f[s+1]for s in range(1,n+1)]
    assert all(x>=0 for x in a)and sum(a)==rho
    for s in range(1,n+1):
        assert sum(a[s-1:])==f[s]
    actual=sum(a[s-1]*min(Fraction(1),Fraction(p**(2*s),N))for s in range(1,n+1))
    # Uniform exact 4th-power guard with generously rounded constant.
    assert actual**4*N<=1000**4
    mvchecks+=1
print('MULTISCALE:',mvchecks,'exact tower envelope checks for C*N^-1/4.')
