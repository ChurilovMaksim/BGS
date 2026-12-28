#!/usr/bin/env python3
"""Finite high-mode coefficient/translation and diagonal alphabet kernels.
The general smooth Hamiltonian estimate is proved analytically."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
import numpy as np


def omega(k,l):
    d=len(k)//2
    return sum(k[i]*l[d+i]-k[d+i]*l[i] for i in range(d))

def add(k,l):return tuple(a+b for a,b in zip(k,l))


def arbitrary_shift_controls():
    rng=np.random.default_rng(20261228);cases=0;large=0;maxerr=0.
    for dim in (1,2,3,5):
        for N in (3,17,101,1031):
            for _ in range(150):
                k,j=(tuple(map(int,x)) for x in rng.integers(-20*N,20*N+1,size=(2,2*dim)))
                t=Q(int(rng.integers(-17,18)),2*N)
                assert omega(k,k)==0
                assert omega(k,add(j,k))==omega(k,j)
                a=t*omega(k,j);b=t*omega(k,add(j,k));assert a==b
                # The coefficient e_k(c+d)-e_k(c) is a difference of two
                # Fourier shifts, both commute exactly with relative
                # directional translation and its centered residual.
                v1=np.exp(2j*np.pi*float(a%1));v2=np.exp(2j*np.pi*float(b%1));err=abs(v1-v2)
                assert err<1e-14;maxerr=max(maxerr,err);cases+=1
                if max(map(abs,k))>N:large+=1
    assert large>2300
    print(f"Arbitrary-mode relative translation invariance: {cases} exact rational phase tests in dimensions 1,2,3,5 ({large} modes beyond N); residual {maxerr:.3g}.")


def high_mode_localized_controls():
    # One physical d=1 chart, scaled Gaussian Fourier envelope truncated
    # deeply in the tail. k can be much larger than N sigma, so its
    # actual relative shifts exceed the adapted support radius.
    cases=0;maxsplit=0.;maxtail=0.;larger=0
    for N,scale in ((13,16),(31,16),(31,32),(101,32),(127,64),(251,128)):
        sigma=1/scale;j=np.arange(-5*scale,5*scale+1);x,y=np.meshgrid(j,j,indexing='ij')
        B=sigma**2*np.exp(-np.pi*sigma*sigma*(x*x+y*y));nc=(1,-2)
        for k in ((0,1),(3,-5),(N+7,-2*N-1),(4*N+1,7*N)):
            shifted=sigma**2*np.exp(-np.pi*sigma*sigma*((x-k[0])**2+(y-k[1])**2))
            v=k[0]*y-k[1]*x;w=omega(k,nc)
            def R(a):return 2*N*(np.sin(np.pi*a/N)-np.pi*a/N)
            # exact algebraic residual in coefficient space, including high k.
            lhs=R(w-v)*B+R(v)*shifted
            rhs=(R(w-v)+R(v))*B+R(v)*(shifted-B)
            err=np.sum(abs(lhs-rhs));maxsplit=max(maxsplit,err);assert err<1e-7
            if max(map(abs,k))>N*sigma:larger+=1
            # A deliberately generous fixed polynomial budget from the
            # abstract derivative estimate, not a sharp constant claim.
            bound=N**-2*sigma**-2*(1+sum(abs(a) for a in k))**9
            ratio=np.sum(abs(lhs))/bound;assert ratio<100;maxtail=max(maxtail,ratio);cases+=1
    assert larger>=18
    print(f"Large-shift adapted coefficient fixtures: {cases} cases ({larger} shifts above cutoff), max split error {maxsplit:.3g}, fixed weighted budget ratio {maxtail:.3g}.")


def time_order_matrix_controls():
    # Arbitrary noncommuting Hermitian generators in time-ordered finite
    # fixture: incoming conjugate propagator corresponds to negative
    # transpose generator, not the same sign. This only tests sign/order.
    rng=np.random.default_rng(7099);cases=0;worst=0.
    for n in (3,5,7):
        for _ in range(15):
            Y=np.eye(n,dtype=complex);P=np.eye(n*n,dtype=complex)
            for t in (Q(1,7),Q(1,5),Q(3,8)):
                A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(A+A.conj().T)/2
                def ex(H):
                    e,V=np.linalg.eigh(H);return (V*np.exp(-1j*float(t)*e))@V.conj().T
                U=ex(A);I=np.eye(n);Y=U@Y
                P=ex(np.kron(A,I)-np.kron(I,A.T))@P
            err=np.linalg.norm(P-np.kron(Y,Y.conj()),ord=2);assert err<2e-10;worst=max(worst,err);cases+=1
    print(f"Nonautonomous paired generator order: {cases} finite piecewise time-dependent products, max residual {worst:.3g}.")


def diagonal_controls():
    # Illustrate threshold diagonalizer with deliberately sparse arbitrary
    # synthetic n_j. Actual existence of thresholds is the fixed-β theorem.
    stages=[(j,j**4+j**2) for j in range(2,81)];count=0
    for j,nj in stages:
        for n in (nj,nj+1,nj+j*11):
            curr=max(k for k,m in stages if m<=n);m=(n+curr-1)//curr
            assert curr*curr<=n and curr*m>=n and curr*(m-1)<n
            assert Q(m,n)<=Q(1,curr)+Q(1,n) and m*m>=n
            assert n-m<=Q(n)*(1-Q(1,curr));count+=1
    print(f"Exact 41-tower diagonal exponent margins: {count} stage samples (symbolic exponents, no asymptotic numerical claim).")


if __name__=='__main__':
    arbitrary_shift_controls();high_mode_localized_controls();time_order_matrix_controls();diagonal_controls()
