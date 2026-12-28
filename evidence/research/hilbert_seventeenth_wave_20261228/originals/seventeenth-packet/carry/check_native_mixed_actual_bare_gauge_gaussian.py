#!/usr/bin/env python3
"""Finite mixed actual/bare affine conditioning, charge variance and scalar gauge tests.
No numerical substitute for the actual semiclassical nonconstant-stripe theorem."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from fractions import Fraction as F
import random
import numpy as np


def C(a,n):return ((3*a[0]+4*a[1])%n,(2*a[0]+3*a[1])%n)
def add(a,b,n):return ((a[0]+b[0])%n,(a[1]+b[1])%n)
def neg(a,n):return ((-a[0])%n,(-a[1])%n)
def sym(a,b,n):return (a[0]*b[1]-a[1]*b[0])%n

def W(a,n):
    u,v=a;x=np.arange(n);M=np.zeros((n,n),dtype=complex);M[x,(x+u)%n]=np.exp(2j*np.pi*((v*(x+pow(2,-1,n)*u))%n)/n);return M

def bare(n):
    x=np.arange(n)[:,None];y=np.arange(n)[None,:]
    return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)

def kron_all(xs):
    B=np.ones((1,1),dtype=complex)
    for X in xs:B=np.kron(B,X)
    return B

def random_kick(n,rng):
    H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2
    vals,E=np.linalg.eigh(H);return (E*np.exp(0.31j*vals))@E.conj().T

def mixed_word(b,U,M,n):
    X=Y=np.eye(n,dtype=complex)
    for a in b:
        Z=W((0,a),n);X=Z@U@X;Y=Z@M@Y
    return np.trace(X),np.trace(Y)

def affine_mixed_tests():
    rng=np.random.default_rng(20261228);cases=terms=0;worst=0.
    for n in (3,5,9):
        M=bare(n);U=random_kick(n,rng)@M;Z=W((0,1),n);d=3
        btab=np.array(list(product(range(n),repeat=d)),dtype=int)
        amps=[mixed_word(tuple(bs),U,M,n) for bs in btab]
        # Single row and a two-row closure/control map, both onto at composite N.
        for Lam in (np.array([[1,1,1]]),np.array([[1,2,0],[0,1,1]])):
            K=Lam.shape[0];yt=np.array(list(product(range(n),repeat=K)),dtype=int);fib=(btab@Lam.T)%n
            assert all(np.sum(np.all(fib==t0,axis=1))==n**(d-K) for t0 in yt)
            orders=[(1,0,0,1),(0,1,1,0),(2,0,0,1)] if n==3 else [(1,0,0,1),(0,1,1,0)]
            for p,q,s,t in orders:
                h=p+q+s+t;assert p!=q
                Uten=kron_all([U]*p+[U.conj()]*q+[M]*s+[M.conj()]*t)
                charges=[1]*p+[-1]*q+[1]*s+[-1]*t
                labels=list(product(range(n),repeat=h));sums=np.array([sum(c*x for c,x in zip(charges,l))%n for l in labels]);assert np.prod(Uten.shape)==n**(2*h)
                assert all(np.sum(sums==c)==n**(h-1) for c in range(n))
                values=np.array([x**p*x.conjugate()**q*y**s*y.conjugate()**t for x,y in amps]);ft={}
                for xi in yt:
                    c=tuple((Lam.T@xi)%n);T=np.eye(n**h,dtype=complex)
                    for a in c:T=((sums==a)[:,None]*Uten)@T
                    ft[tuple(xi)]=np.trace(T)
                    direct=np.mean(values*np.exp(-2j*np.pi*(btab@np.array(c)%n)/n))
                    err=abs(ft[tuple(xi)]-direct);worst=max(worst,err);assert err<1e-8;terms+=1
                for tgt in yt:
                    direct=np.mean(values[np.all(fib==tgt,axis=1)])
                    inverse=sum(np.exp(2j*np.pi*(np.dot(xi,tgt)%n)/n)*ft[tuple(xi)] for xi in yt)
                    err=abs(direct-inverse);worst=max(worst,err);assert err<1e-7;cases+=1
    print(f"Finite mixed affine representation checks: {terms} exact-projector numerical Fourier terms, {cases} fibre moments, max error {worst:.3g}.")


def charge_tests():
    # Exact first-stripe coefficient (up to nonzero real normalization):
    # -exp(-i alpha0)/400 = (3+4i)/2000, J(7,-5)=(5,7).
    c=(F(3,2000),F(4,2000));Fcoef=(7*c[0],7*c[1]);shifted=(-2*Fcoef[0],-2*Fcoef[1]);assert shifted!=(0,0)
    num=comm=0
    for n in (3,5,7,9,15):
        for x,y in product(range(n),repeat=2):
            a=(x,y);u=(2%n,3%n);v=(4%n,1%n)
            assert add(add(add(add(a,u,n),v,n),neg(u,n),n),neg(v,n),n)==a;comm+=1
        # pairwise independent, genuinely not jointly independent labels
        vals=[F(i*i,n*n) for i in range(n)];mu=sum(vals)/n;var=sum((v-mu)**2 for v in vals)/n
        for bs in product(range(-2,3),repeat=3):
            if not any(bs):continue
            outcomes=[bs[0]*vals[x]+bs[1]*vals[y]+bs[2]*vals[(x+y)%n] for x,y in product(range(n),repeat=2)]
            mean=sum(outcomes)/(n*n);sigma=sum((w-mean)**2 for w in outcomes)/(n*n)
            assert sigma==var*sum(b*b for b in bs);num+=1
    print(f"Exact nonconstant charge/commuting bare control: {comm} translation commutators, {num} pairwise-independent variance cases.")


def scalar_strip_tests():
    rng=np.random.default_rng(137);cases=0;worst=0.
    for n in (3,5,9,15):
        M=bare(n);K=random_kick(n,rng);U=K@M;eye=np.eye(n,dtype=complex)
        for _ in range(12):
            bs=[int(x) for x in rng.integers(0,n,size=4)];a=(0,0)
            for b in bs:a=add(C(a,n),(0,b),n)
            x=C(C(a,n),n);u=-pow(4,-1,n)*x[0]%n;w=(-x[1]-3*u)%n;bs.extend([u,w]);a=(0,0);V=eye;Y=eye;Y0=eye
            for b in bs:
                ca=C(a,n);T=W(ca,n);V=(T.conj().T@K@T@M)@V;Z=W((0,b),n);Y=(Z@U)@Y;Y0=(Z@M)@Y0;a=add(ca,(0,b),n)
            assert a==(0,0);A=np.trace(Y);B=np.trace(Y0);D=np.trace(np.linalg.matrix_power(M,len(bs)));c=np.trace(V);assert abs(D)>1-1e-9
            for p,q in ((1,0),(0,1),(2,1),(1,3),(3,0),(0,2)):
                if p>q:rhs=A**p*A.conjugate()**q*(B.conjugate()/D.conjugate())**(p-q)
                else:rhs=A**p*A.conjugate()**q*(B/D)**(q-p)
                err=abs(c**p*c.conjugate()**q-rhs);worst=max(worst,err);assert err<1e-7;cases+=1
    print(f"Physical scalar-stripping mixed moment identity: {cases} finite cases, max error {worst:.3g}.")

if __name__=='__main__':
    affine_mixed_tests();charge_tests();scalar_strip_tests()
