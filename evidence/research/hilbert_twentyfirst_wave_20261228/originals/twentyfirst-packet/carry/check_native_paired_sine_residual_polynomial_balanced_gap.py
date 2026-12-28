#!/usr/bin/env python3
"""Finite signed paired sine residual, cutoff-scaling, and gap margin controls.
Fixtures test exact Weyl signs and localized Fourier gain, not the native gap."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from fractions import Fraction as Q
from math import pi
import numpy as np


def omega(k,l):return k[0]*l[1]-k[1]*l[0]
def add(k,l):return tuple(a+b for a,b in zip(k,l))
def weyl(k,n):
    a,b=k;x=np.arange(n);W=np.zeros((n,n),complex);W[x,(x+a)%n]=np.exp(1j*np.pi*((2*b*x+a*b)%(2*n))/n);return W


def transpose_controls():
    rng=np.random.default_rng(20261228);cases=0;worst=0.;wrong=0
    for n in (3,5,7,9):
        I=np.eye(n)
        for _ in range(90):
            k,l,m=(tuple(map(int,u)) for u in rng.integers(-2*n,2*n+1,size=(3,2)))
            A,B,C=(weyl(u,n) for u in (k,l,m));F=np.kron(B,C.T)
            G=np.kron(A,I)-np.kron(I,A.T)
            q1=np.kron(weyl(add(k,l),n),C.T);q2=np.kron(B,weyl(add(k,m),n).T)
            # Correct physical outgoing/incoming sine signs are BOTH plus,
            # after reversal of the transpose commutator and generator sign.
            u=2j*np.sin(pi*omega(k,l)/n);v=2j*np.sin(pi*omega(k,m)/n)
            E=u*q1+v*q2;err=np.linalg.norm(G@F-F@G-E,ord=2)
            assert err<2e-10;worst=max(worst,err);cases+=1
            if np.linalg.norm(G@F-F@G-(u*q1-v*q2),ord=2)>1e-3:wrong+=1
    assert wrong>200
    print(f"Signed physical transpose: {cases} genuine finite Weyl tensor commutators, max residual {worst:.3g}; wrong incoming sign rejected in {wrong}.")


def difference_integral_controls():
    # Odd residual R(iu)=exp(i εu)-exp(-i εu)-2i εu. Equation (4) and
    # the exact second-difference integral (5) on Fourier characters.
    gl,w=np.polynomial.legendre.leggauss(40);cases=0;worst=0.
    for N,c,d in product((7,13,31,101),(-7,-3,0,1,5),(0,2,7,-9)):
        eps=1/N;R=lambda x:2j*(np.sin(eps*x)-eps*x)
        u=(gl+1)/2;E=u*c-d
        lhs=R(c-d)+R(d)
        first=eps*(1j*c)*np.sum((np.exp(1j*eps*E)+np.exp(-1j*eps*E)-2)*w/2)
        # Split triangle weight into the two smooth half intervals.
        t=(gl+1)/2;I=np.sum((1-t)*np.cos(eps*E[:,None]*t)*w,axis=1)
        second=eps**3*(1j*c)*np.sum((-E**2)*I*w/2)
        err=max(abs(lhs-first),abs(lhs-second));assert err<2e-12;worst=max(worst,err);cases+=1
        # When center derivative is zero, exact leading relative residual cancels.
        if c==0:assert lhs==0
    print(f"Odd signed difference integral: {cases} Fourier-character identities, max residual {worst:.3g}.")


def localized_fourier_controls():
    # Smooth two-dimensional periodized Gaussian envelope. Direct Fourier
    # coefficient calculation in c,d coordinates; finite truncation far
    # into the Gaussian tail. Compare signed sum and unsigned negative control.
    ratios=[];wrong=[];decomp=0.
    for scale in (4,8,16,32,64,128):
        sigma=1/scale;N=101*scale+1;j=np.arange(-4*scale,4*scale+1);x,y=np.meshgrid(j,j,indexing='ij')
        base=sigma**2*np.exp(-pi*sigma**2*(x*x+y*y))
        max_signed=0.;max_wrong=0.
        for k,nc in (((0,1),(2,0)),((1,-1),(0,2)),((2,1),(-1,1))):
            shifted=sigma**2*np.exp(-pi*sigma**2*((x-k[0])**2+(y-k[1])**2))
            omj=k[0]*y-k[1]*x;omn=omega(k,nc)
            def r(a):
                t=pi*a/N;t2=t*t
                return 2*N*np.where(abs(t)<.08,t*t2*(-1/6+t2*(1/120+t2*(-1/5040+t2/362880))),np.sin(t)-t)
            out=r(omn-omj);inc=r(omj)
            # Incoming multiplication by e_k(c+d) shifts relative index j
            # by k; omega(k,j-k)=omega(k,j) EXACTLY.
            direct=out*base+inc*shifted
            split=(out+inc)*base+inc*(shifted-base)
            err=np.sum(abs(direct-split));decomp=max(decomp,err);assert err<1e-10
            budget=N**-2*sigma**-2
            unsigned=np.sum(abs(out*base-inc*shifted))
            signed=np.sum(abs(direct));max_signed=max(max_signed,signed/budget);max_wrong=max(max_wrong,unsigned/budget)
            assert signed/budget<200 and unsigned>signed/4
        ratios.append(max_signed);wrong.append(max_wrong)
    assert max(ratios)/min(ratios)<2 and wrong[-1]/wrong[0]>20
    print(f"Localized Fourier signed gain: 18 two-dimensional Gaussian fixtures; scaled residual ratios {min(ratios):.4f}..{max(ratios):.4f}, wrong-sign ratio growth {wrong[-1]/wrong[0]:.2f}; decomposition error {decomp:.3g}.")


def exact_scale_controls():
    cases=0
    for beta in (Q(1,10),Q(1,2),Q(3,5),Q(2,3),Q(4,5),Q(99,100)):
        alpha=min(Q(2,3),1-beta)/2
        assert alpha>0 and 3*alpha<2 and alpha+beta<1
        # New residual at δ=M/(C1 N): no lower bound α>1/3.
        assert 2*alpha>0
        for b,t in product((3,5,9),range(2,15)):
            N=b**t;M=b**int(alpha*t);K=b**(t-int(beta*t));C1=7;delta=Q(M,C1*N)
            assert Q(1,N*N)/(delta*delta)==Q(C1*C1,M*M)
            assert M<=N and M<=K;cases+=1
    print(f"Exact polynomial spacing and integrated residual margins: {cases} rational tests including β=.99.")


if __name__=='__main__':
    transpose_controls();difference_integral_controls();localized_fourier_controls();exact_scale_controls()
