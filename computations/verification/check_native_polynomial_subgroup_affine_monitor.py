#!/usr/bin/env python3
"""Finite subgroup coset, ordinary Weyl high-carrier and rate controls.
The native semiclassical gap is analytic, not replaced by finite fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as F
from math import gcd
import numpy as np
import sympy as sp


def W_ord(a,b,n):
    x=np.arange(n);M=np.zeros((n,n),dtype=complex);M[x,(x+a)%n]=np.exp(1j*np.pi*((2*b*x+a*b)%(2*n))/n);return M

def bare(n):
    x=np.arange(n)[:,None];y=np.arange(n)[None,:]
    return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)

def tensor(xs):
    A=np.ones((1,1),complex)
    for X in xs:A=np.kron(A,X)
    return A

def carrier_and_alias():
    num=alias=roots=0
    z=sp.Symbol('z')
    for n,h in ((3,1),(9,3),(15,3),(27,3),(41,1),(45,5),(81,9),(123,3)):
        K=n//h;assert h*K==n and n%2==1
        cyclo=sp.Poly(sp.cyclotomic_poly(K,z),z)
        for w in range(K):
            cts=[0]*K
            for j in range(K):cts[w*j%K]+=1
            p=sp.Poly(sum(c*z**i for i,c in enumerate(cts)),z)
            assert p.rem(cyclo)==sp.Poly(K if w==0 else 0,z);roots+=1
        for c in range(-K//2+1,K//2+1):
            for k in range(-4,5):
                f=c+K*k
                assert f%K==c%K
                if k:assert 2*abs(f)>=K*abs(k)
                alias+=1
        for x,k1,k2,v1,v2 in product((0,1,n-1),(-2*n-1,-1,0,1,2*n+1),(-3,0,4),(0,1),(0,1)):
            a=k1+h*v1;b=k2+h*v2;c=-h*v1;d=-h*v2
            # Exact exponent of the product at a given row x, modulo 2N.
            lhs=2*b*x+a*b+2*d*(x+a)+c*d
            rhs=2*(b+d)*x+(a+c)*(b+d)+(a*d-b*c)
            assert (lhs-rhs)%(2*n)==0
            assert a*d-b*c==h*(k2*v1-k1*v2)
            # Ordinary-half versus modular-half differs by exactly parity.
            ordinary=2*b*x+a*b;modular=2*b*(x+pow(2,-1,n)*a)
            assert (ordinary-modular-n*a*b)%(2*n)==0
            num+=1
    print(f"Exact subgroup character/alias/carrier arithmetic: {roots} cyclotomic sums, {alias} centered aliases, {num} ordinary-half carrier and parity tests.")


def rate_checks():
    num=0
    for beta in (F(1,10),F(1,5),F(1,3),F(2,5),F(49,100)):
        alpha=(F(1,2)+min(F(2,3),1-beta))/2;eps=(F(2,1)/beta-4)/2
        assert F(1,2)<alpha<F(2,3) and alpha<1-beta and beta*(4+eps)<2
        assert 2-3*alpha>0 and 2-2*beta-2*alpha>0 and alpha-beta>0 and alpha-F(1,2)>0
        for m in (3,7,9):
            for k in range(2,14):
                N=m**k;h=m**int(beta*k);K=N//h
                assert h**2<=N
                for t in (F(-11,5),F(-1,7),F(0),F(3,8),F(9,4)):
                    j=round(t*K/h);s=F(j,K);err=abs(h*s-t)
                    assert err<=F(h,K)
                    for Fz in (F(-9,10),F(0),F(2,3)):
                        # exact linear shear high-carrier ratio fixture
                        assert abs(h*s*Fz-t*Fz)<=F(h*h,N)*abs(Fz);num+=1
    print(f"Exact subgroup high-carrier time rounding and exponent margins: {num} rational scale tests.")


def coset_tensor():
    rng=np.random.default_rng(20261228);cases=terms=rank=0;worst=0.
    for n,h in ((9,3),(15,3),(27,3)):
        K=n//h;M=bare(n);H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2
        vals,E=np.linalg.eigh(H);U=(E*np.exp(0.17j*vals))@E.conj().T@M
        residues=tuple(int(x) for x in rng.integers(0,h,size=3))
        indices=list(product(range(K),repeat=3));vals_trace=[]
        for u in indices:
            Y=np.eye(n,dtype=complex)
            for a,r in zip(u,residues):Y=W_ord(0,r+h*a,n)@U@Y
            vals_trace.append(np.trace(Y))
        indices=np.array(indices);vals_trace=np.array(vals_trace)
        modes=np.arange(K)
        for p,q in (((1,0),(0,1),(1,1)) if n<=15 else ((1,0),(0,1))):
            degree=p+q;Ut=tensor([U]*p+[U.conj()]*q)
            labels=np.array(list(product(range(n),repeat=degree)));signs=np.array([1]*p+[-1]*q);charge=(labels@signs)%n
            assert all(np.sum(charge%K==c)==n**degree//K for c in modes);rank+=K
            values=vals_trace**p*vals_trace.conjugate()**q
            for Lam in ((1,1,1),(1,2,0)):
                fibres=(indices@np.array(Lam))%K;assert all(np.sum(fibres==c)==K**2 for c in modes)
                ft=[]
                for xi in modes:
                    c=tuple((np.array(Lam)*xi)%K);A=np.eye(n**degree,dtype=complex)
                    for r,a in zip(residues,c):
                        phase=np.exp(2j*np.pi*r*charge/n);A=((phase*(charge%K==a))[:,None]*Ut)@A
                    f=np.trace(A);direct=np.mean(values*np.exp(-2j*np.pi*((indices@np.array(c))%K)/K));err=abs(f-direct);worst=max(worst,err);assert err<1e-8;ft.append(f);terms+=1
                for target in modes:
                    direct=np.mean(values[fibres==target]);inverse=sum(f*np.exp(2j*np.pi*xi*target/K) for xi,f in enumerate(ft))
                    err=abs(inverse-direct);worst=max(worst,err);assert err<1e-7;cases+=1
    print(f"Finite actual bare plus kick-fixture subgroup coset moments: {terms} projector Fourier terms, {cases} fibre moments, {rank} exact rank counts, max error {worst:.3g}.")

if __name__=='__main__':
    carrier_and_alias();rate_checks();coset_tensor()
