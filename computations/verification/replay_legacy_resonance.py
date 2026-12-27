"""Exact independent finite algebra; no infinite-orbit theorem inferred."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod
import sympy as sp
Z=(0,0)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def scale(a,c): return a[0]*c,a[1]*c
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def mv(A,v): return tuple(sum(x*y for x,y in zip(row,v)) for row in A)
def inv(A): return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def canon(A,v):
    assert v!=Z
    ai=inv(A); key=lambda u: (u[0]**2+u[1]**2,*u)
    while True:
        w=min(v,mv(A,v),mv(ai,v),key=key)
        if key(w)==key(v): return v
        v=w
def line():
    rng=Random(183105)
    cases=0
    for T,s in product(range(3,9),(-1,1)):
        B=((0,-1),(1,T));A=tuple(tuple(s*x for x in row) for row in B)
        aa=[1,T+1]
        while aa[-1]<=34: aa.append(T*aa[-1]-aa[-2])
        for v in ((1,0),(2,2)):
            Bv=mv(B,v);Av=mv(A,v);D=det(v,Bv)
            for _ in range(4):
                M=18
                c={n:(rng.randrange(-3,4),rng.randrange(-3,4)) for n in range(1,M+1)}
                c.update({-n:conj(c[n]) for n in range(1,M+1)})
                # raw h / (-pi D), independent of the recurrence claim
                h=defaultdict(lambda:Z)
                for n,l in product(c,repeat=2):
                    k=add(scale(v,n),scale(Av,l))
                    a=scale(mul(c[n],c[l]),n*l*s)
                    h[canon(A,k)]=add(h[canon(A,k)],a)
                def d(n):
                    return scale(c.get(n,Z),n)
                for m in range(1,M+1):
                    q=mul(d(m),d(m)) if s==1 else mul(d(m),conj(d(m)))
                    for a,b in zip(aa,aa[1:]):
                        if s==1: t=mul(conj(d(a*m)),d(b*m))
                        else: t=(mul(d(a*m),d(b*m))[0],0)
                        q=add(q,scale(t,-2))
                    assert h[canon(A,scale(add(v,Bv),m))]==q,(T,s,v,m)
                    cases+=1
    return cases

def box():
    # beta=1; down-closed exponent boxes for first two dilation pairs T=3.
    T=3; a=[1,4]
    while a[-1]<10**12:a.append(T*a[-1]-a[-2])
    J=2
    primes=sorted(set(p for i in a[:J+2] for p in sp.factorint(i)))
    # a_0..a_3 = 1,4,11,29
    assert primes==[2,11,29]
    sizes=[]
    for L in (6,12,24):
        # ratio cross overlap exactly product of remaining exponent lengths
        cross=[]
        for x,y in zip(a,a[1:]):
            ux,uy=sp.factorint(x),sp.factorint(y)
            if (set(ux)|set(uy))-set(primes): break
            overlap=prod(max(0,L-max(ux.get(p,0),uy.get(p,0))) for p in primes)
            cross.append(F(overlap,L**len(primes)*x*y))
        sizes.append(1-2*sum(cross,F(0)))
    assert sizes[0]>sizes[1]>sizes[2]>0
    return [str(x) for x in sizes]

def jet():
    u,z,L,a=sp.symbols("u z L a")
    G=(u*u-z*z+a*u*z)**2+u*u*z*z
    GS=G.subs({u:L*u,z:z/L},simultaneous=True)
    h=sp.Poly(sp.expand(sp.diff(G,u)*sp.diff(GS,z)-sp.diff(G,z)*sp.diff(GS,u)),u,z)
    assert sp.simplify(h.coeff_monomial(u**3*z**3)-16*(L**2-L**-2)*(2*a**2-L**2-L**-2)) == 0
    assert all(r+s==6 for (r,s),_ in h.terms())
    V=sum(c/(1-L**(r-s))*u**r*z**s for (r,s),c in h.terms() if r!=s)
    dif=sp.Poly(sp.expand(V-V.subs({u:L*u,z:z/L},simultaneous=True)-h.as_expr()),u,z)
    assert all(sp.simplify(c)==0 for powers,c in dif.terms() if powers!=(3,3))
    return True
if __name__=='__main__':
    print("PASS signed Fourier-line direct orbit coefficients",line())
    print("PASS finite beta=1 multiplicative box ratios (selected finite primes)",box())
    print("PASS local sextic monomial inversion",jet())
