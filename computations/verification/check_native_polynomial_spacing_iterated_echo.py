#!/usr/bin/env python3
"""Finite exact iterated Weyl echo/calibration controls, not a spectral-gap proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
from math import ceil, sin, pi, hypot
import numpy as np


def omega(k,l):return k[0]*l[1]-k[1]*l[0]
def add(k,l):return (k[0]+l[0],k[1]+l[1])


def multiplier_tests():
    rng=np.random.default_rng(20261228);cases=0;worst=0.
    for N in (3,9,25,81,243):
        for _ in range(500):
            k,l,r=(tuple(map(int,x)) for x in rng.integers(-2*N,2*N+1,size=(3,2)))
            assert omega(k,l)+omega(add(k,l),r)==omega(l,r)+omega(k,add(l,r))
            assert omega(k,tuple(-v for v in k))==0
            wt=lambda v:(1+hypot(*v)**2)**.5
            for m in (1,2,3,5):
                lhs=abs(2*N*sin(pi*omega(k,l)/N)*(wt(add(k,l))**m-wt(l)**m))
                bound=2*pi*m*2**m*wt(k)**(m+1)*wt(l)**m
                assert lhs<=bound+1e-8;worst=max(worst,lhs/bound);cases+=1
    # Finite Galerkin restriction of the exact skew adjoint commutator on
    # integer-label H^0, before any dimensional alias.
    ks=list(product(range(-3,4),repeat=2));idx={k:i for i,k in enumerate(ks)};maxerr=0.
    for N in (5,11,45):
        L=np.zeros((len(ks),len(ks)),complex)
        b={(2,1):.15+.23j,(-2,-1):.15-.23j,(1,-2):-.31j,(-1,2):.31j}
        for l in ks:
            for k,v in b.items():
                if add(k,l) in idx:L[idx[add(k,l)],idx[l]]+=-2*N*sin(pi*omega(k,l)/N)*v
        err=np.linalg.norm(L+L.conj().T);assert err<1e-10;maxerr=max(maxerr,err)
    print(f"Exact cocycle and weighted commutator multipliers: {cases} tests, max bound ratio {worst:.5f}; integer-label skew Galerkin error {maxerr:.3g}.")


def weyl(a,b,n):
    x=np.arange(n);W=np.zeros((n,n),complex);W[x,(x+a)%n]=np.exp(1j*np.pi*((2*b*x+a*b)%(2*n))/n);return W

def bare(n):
    x=np.arange(n)[:,None];y=np.arange(n)[None,:]
    return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
def expH(H,t):
    v,X=np.linalg.eigh(H);return (X*np.exp(1j*t*v))@X.conj().T

def exact_recursion_tests():
    count=0;worst=0.;der=0.
    for n,h in ((9,3),(25,5),(27,9),(49,7)):
        M=bare(n);eta=h/n;tau=.017;T=weyl(0,h,n);Tb=weyl(-4*h,3*h,n);Z0=weyl(0,h-1,n)
        Xs=[weyl(*k,n) for k in ((1,-1),(2,0),(0,3))];freq=(-1,-2,0);coeff=(.04+.03j,-.05j,.02)
        def A(s,j=0):
            Y=sum(c*np.exp(2j*np.pi*k*s)*(2j*np.pi*k)**j*X for c,k,X in zip(coeff,freq,Xs));return Y+Y.conj().T
        K0=expH(A(0),n*tau)
        def base(s):
            H=A(s);e,X=np.linalg.eigh(H);d=n*tau*(e[:,None]-e[None,:]);I=np.exp(-.5j*d)*np.sinc(d/(2*np.pi))
            B=tau*M.conj().T@X@(I*(X.conj().T@A(s,1)@X))@X.conj().T@M
            E=M.conj().T@K0.conj().T@expH(H,n*tau)@M
            return E,B
        def adj(U,A):return U@A@U.conj().T
        def build(s,j):
            E,B=base(s);F=adj(T,E)@E.conj().T;BF=adj(E,adj(T,B)-B)
            H=E.conj().T@F@E;BH=adj(E.conj().T,BF)+B-adj(H.conj().T,B)
            V=Z0.conj().T@Tb.conj().T;Q0=adj(V,H);B0=adj(V,BH)
            for k in range(2,j+1):
                A0=weyl(0,k*h,n);B0=adj(Q0,adj(A0,B0)-B0);Q0=adj(A0,Q0)@Q0.conj().T
            return Q0,B0
        U=K0@M;D=Z0.conj().T@U.conj().T@T@U@Z0;G=D.conj().T@T@D@T.conj().T
        gamma=np.exp(2j*np.pi*(4*h*h%n)/n)
        for j in (1,2,3,4):
            Q0,B0=build(eta,j);err=np.linalg.norm(Q0-(G/gamma if j==1 else G),ord=2)
            assert err<2e-10;worst=max(worst,err);count+=1
            A1=weyl(0,(j+1)*h,n);G=adj(A1,G/gamma if j==1 else G)@(G/gamma if j==1 else G).conj().T
            for s in (0.,eta/3,eta):
                eps=2e-6;Q0,B0=build(s,j);diff=(build(s+eps,j)[0]-build(s-eps,j)[0])/(2*eps)
                err=np.linalg.norm(diff-1j*n*Q0@B0,ord=2);assert err<1e-6;der=max(der,err)
    print(f"Ordered iterated group commutator: {count} matrix word checks max {worst:.3g}; 48 exact right-generator formula derivative fixtures max {der:.3g}.")


def calibration():
    count=0;largest=0
    for a in (3,5,7,9,11):
        for t in range(3,30):
            N=a**t
            for b in range(1,t):
                h=a**b;eta=Q(h,N);assert N%h==0 and eta>0
                if N*eta**2<=1:continue
                r=3
                while N*eta**r>1:r+=1
                assert N*eta**(r-1)>1 and N*eta**r<=1
                j=r-1;m=ceil(1/(N*eta**r));last=m*eta;kappa=N*eta**r*m
                assert 1<=kappa<=2 and last<=eta+1/(N*eta**(r-1))
                assert last>=eta and j>=2 and r<=ceil(Q(t,t-b))+1
                largest=max(largest,r);count+=1
    print(f"Exact rational subgroup echo calibration: {count} divisor cases, largest tested echo threshold {largest}.")


if __name__=='__main__':
    multiplier_tests();exact_recursion_tests();calibration()
