#!/usr/bin/env python3
"""Exact modular gauge closure and bridge fibres; finite physical matrix telescope.
The large-N radial-law input is TRACE1939, not this finite simulation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from collections import Counter
from fractions import Fraction as F
import random
import numpy as np


def C(a,n):return ((3*a[0]+4*a[1])%n,(2*a[0]+3*a[1])%n)
def add(a,b,n):return ((a[0]+b[0])%n,(a[1]+b[1])%n)
def neg(a,n):return ((-a[0])%n,(-a[1])%n)
def mul(a,b,n):return ((a[0]*b)%n,(a[1]*b)%n)
def sym(a,b,n):return (a[0]*b[1]-a[1]*b[0])%n
v0=(0,1)
def advance(a,b,n):return add(C(a,n),mul(v0,b,n),n)
def positions(b,n,start=(0,0)):
    aa=[start]
    for t in b:aa.append(advance(aa[-1],t,n))
    return aa

def solve2(a,end,n):
    diff=add(end,neg(C(C(a,n),n),n),n)
    u=pow(4,-1,n)*diff[0]%n
    w=(diff[1]-3*u)%n
    assert positions((u,w),n,a)[-1]==end
    return u,w

def bridge_block(n,length,a,b):
    for head in product(range(n),repeat=length-2):
        x=positions(head,n,a)[-1]
        yield head+solve2(x,b,n)


def modular_phase_checks():
    count=0;walk=0;rng=random.Random(1939)
    for n in (3,5,7,9,15,21,41):
        half=pow(2,-1,n);v=C(v0,n)
        seen={add(mul(v,i,n),mul(v0,j,n),n) for i in range(n) for j in range(n)}
        assert len(seen)==n*n;walk+=len(seen)
        for _ in range(120):
            a=(rng.randrange(n),rng.randrange(n));b=rng.randrange(n);c=C(a,n);ap=advance(a,b,n);bv=mul(v0,b,n)
            # Exact Weyl product exponents of W_{-a'} W_{bv}.
            assert add(neg(ap,n),bv,n)==neg(c,n)
            assert (half*sym(neg(ap,n),bv,n)+half*sym(c,bv,n))%n==0
            # Reverse edge and endpoint solve, even composite modulus.
            e=(rng.randrange(n),rng.randrange(n));solve2(a,e,n);count+=1
    print(f"Exact modular gauge arithmetic: {count} local phase/endpoint tests, {walk} two-step reachable endpoints.")


def bridge_checks():
    checks=words=0
    for n in (3,5,9):
        for end in ((0,0),(1%n,2%n)):
            data=Counter();total=0;zero=0
            for b in bridge_block(n,6,(0,0),end):
                a=positions(b,n);assert a[-1]==end
                key=(a[2],a[4]);data[key]+=1;total+=1;zero+=not any(b)
            assert total==n**4 and len(data)==n**4 and set(data.values())=={1}
            assert zero==int(end==(0,0))
            A={(0,0),(1,0)};B={(0,0),(0,1),(1,1)}
            exact=sum(k for (x,y),k in data.items() if x in A and y in B)
            assert F(exact,total)==F(len(A)*len(B),n**4)
            checks+=1;words+=total
        # Two closed anchored intervals: independent interior samples.
        for anchor in ((0,0),(1%n,1%n)):
            A=list(bridge_block(n,4,(0,0),anchor));B=list(bridge_block(n,4,anchor,(0,0)))
            data=Counter();zero=0
            for u,v in product(A,B):
                b=u+v;a=positions(b,n);assert a[4]==anchor and a[8]==(0,0)
                data[(a[2],a[6])]+=1;zero+=not any(b)
            assert sum(data.values())==n**4 and len(data)==n**4 and set(data.values())=={1}
            assert zero==int(anchor==(0,0));checks+=1;words+=n**4
            S={(0,0),(1,0)}
            n0=sum(c for (a,b),c in data.items() if a in S or b in S)
            p=F(len(S),n*n);assert F(n0,n**4)==1-(1-p)**2
    print(f"Exact conditioned Markov bridge fibres: {checks} anchor/sample tests, {words} enumerated gauge words.")


def W(a,n):
    u,v=a;x=np.arange(n);M=np.zeros((n,n),dtype=complex);M[x,(x+u)%n]=np.exp(2j*np.pi*((v*(x+pow(2,-1,n)*u))%n)/n);return M

def bare(n):
    x=np.arange(n)[:,None];y=np.arange(n)[None,:]
    return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)

def physical_checks():
    rng=np.random.default_rng(20261228);num=0;err=0.
    for n in (3,5,7,9,15):
        M=bare(n);eye=np.eye(n);assert np.linalg.norm(M@M.conj().T-eye)<1e-12
        for _ in range(3):
            # Nontrivial finite kick fixture; the algebra is independent of K.
            H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2
            vals,E=np.linalg.eigh(H);K=(E*np.exp(0.37j*vals))@E.conj().T;U=K@M
            for _ in range(10):
                bs=[int(x) for x in rng.integers(0,n,size=4)];end=positions(bs,n)[-1]
                bs+=list(solve2(end,(0,0),n));aa=positions(bs,n);Y=eye;V=eye;gamma=1+0j
                for a,ap,b in zip(aa,aa[1:],bs):
                    c=C(a,n);bv=mul(v0,b,n);Zb=W(bv,n);wa=W(a,n);wp=W(ap,n);wc=W(c,n)
                    assert np.linalg.norm(M@wa@M.conj().T-wc)<1e-12
                    phase=np.exp(2j*np.pi*((-pow(2,-1,n)*sym(c,bv,n))%n)/n)
                    T=wc.conj().T@K@wc@M
                    e=float(np.linalg.norm(wp.conj().T@Zb@U@wa-phase*T));err=max(err,e);assert e<1e-11
                    Y=Zb@U@Y;V=T@V;gamma*=phase
                e=float(np.linalg.norm(Y-gamma*V));err=max(err,e);assert e<1e-10
                assert abs(abs(np.trace(Y))**2-abs(np.trace(V))**2)<1e-9
                num+=1
    print(f"Numerical genuine bare-Weyl gauge telescope fixtures: {num} closed words, max matrix error {err:.3g}.")

if __name__=='__main__':
    modular_phase_checks();bridge_checks();physical_checks()
