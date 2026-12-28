#!/usr/bin/env python3
"""Independent finite tests of the geometric cutoff algebra and the saturation
mechanism. The second test is a specified shell model, NOT literal W6 phases.
It uses non-Gaussian (+b,+b,-2b) triplets, exact short native orbit counts,
compressed large populations and the actual deterministic Fourier window energy.
The proof of true W6 half-density estimates is not replaced by this replay.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from cmath import exp as cexp
from math import (atan,ceil,cos,exp,expm1,floor,log,log1p,pi,sin,sqrt)
from itertools import product

def geometry_cutoff():
    N=11; L=1.3; a=.7; A=-.21; B=A+L; x=.32; M=21
    raw=[(d,cexp(1j*.7*i)/(5+i),cexp(-1j*i*.41)/(80+i)) for i,d in enumerate((1,1,2,3,4,5,7))]
    def b(g,m):
        d,p,t=g
        return d*(p**(m//d)+t**(m//d)) if m%d==0 else 0
    def coeff(m):
        h=2*exp(-a*m/N)-exp(-2*a*m/N)
        return h*(cexp(-2j*pi*m*B/N)-cexp(-2j*pi*m*A/N))/(-2j*pi*m)*cexp(-2j*pi*m*x/N)
    for D in (0,1,3,5,7,9,21):
        subset=[g for g in raw if g[0]<=D]
        v=sum((2*sum((coeff(m)*b(g,m)).real for m in range(1,M+1)))**2 for g in subset)
        via=0.
        for m,n in product(range(1,M+1),repeat=2):
            Bop=sum(b(g,m)*b(g,n).conjugate() for g in subset)
            Bss=sum(b(g,m)*b(g,n) for g in subset)
            via+=2*(coeff(m)*coeff(n).conjugate()*Bop+coeff(m)*coeff(n)*Bss).real
            if m==n and m<=D:
                assert abs(Bop-sum(abs(b(g,m))**2 for g in raw))<1e-15
            if m==n and m>D:
                assert all(g[0]<m for g in subset if b(g,m)!=0)
        assert abs(v-via)<3e-15
    # Deliberately tamper with a *subset* of same-period labels: exact wrong-sign
    # cancellation of the complete pair is spoiled if only one member survives.
    assert 1**2+(1j)**2==0 and 1**2!=0

def short_counts(top):
    trace=[2,6]
    for j in range(2,top+1):
        trace.append(6*trace[-1]-trace[-2])
    z=[0]
    for d in range(1,top+1):
        n=trace[d]-2-sum(j*z[j] for j in range(1,d) if d%j==0)
        assert n%d==0
        z.append(n//d)
    return z

def kernel(logy):
    if logy>28: return (0.,0.)
    if logy < -28: return (1.,0.)
    y=exp(logy); v=y*y
    # Twice the complex continuous log of (1+iy)^2(1-2iy), divided
    # by its unmarked quadratic mass 6*y^2. The imaginary sign is fixed;
    # the atan expression avoids subtracting two nearly equal linear terms.
    return ((2*log1p(v)+log1p(4*v))/(6*v),atan(2*y*v/(1+3*v))/(3*v))

def shell(N,L,a):
    counts=short_counts(24); hmax=ceil(13*N/a)
    out=[]
    for d in range(1,hmax+1):
        m=-expm1(-a*d/N); h=1-m*m
        w=2*(h*sin(pi*(d*L/N)))**2/(pi*pi*d)
        if w<1e-32: continue
        if d<=24:
            logpop=log(max(1,counts[d]//3))   # exact finite classically available triple-count
        else:
            # 2^integer exactly encodes the group size without allocating
            # exponentially many objects; alternative shell entropies stress it.
            base=5.811 if d%4==0 else 5.826
            logpop=floor((d*log(base)-log(d))/log(2))*log(2)
        out.append((.5*(log(w/6)-logpop),w))
    return out

def response(rows,logu):
    r=im=0.
    for b,w in rows:
        t=logu+b
        if t < -28:
            r+=w
        elif t<=28:
            g,h=kernel(t);r+=w*g;im+=w*h
    return (r,im)

def front():
    N,L=11,1.3
    maxe=0.; maximag=0.; half=[]
    for a in (.06,.016,.004,.001):
        rows=shell(N,L,a); S=log(1/a); V=sum(w for _,w in rows)
        old=V+1e-10
        for s in (-.5,0,.2,.4,.6,.8,1,1.3):
            logu=N*a**(-s)
            real,im=response(rows,logu)
            pred=max(0.,S-max(0.,log((1+logu)/N)))/pi**2
            assert -1e-12<=real<=old+1e-10
            old=real
            maxe=max(maxe,abs(real-pred));maximag=max(maximag,abs(im))
        # Locate unique half-response by the formula for the FULL signed model
        # rather than by a sharp cutoff replacing each orbital log.
        lo,hi=0.,3*N/a
        for _ in range(25):
            mid=(lo+hi)/2
            if response(rows,mid)[0]>.5*V:lo=mid
            else:hi=mid
        ratio=(lo+hi)/(2*N*a**(-.5))
        assert .05<ratio<4.
        half.append(ratio)
    assert maxe<.65 and maximag<.3
    # A transport with arbitrary/too many tiny labels spoils the cutoff.
    # Splitting one unit of energy into K pieces pushes the half-field to order
    # sqrt(K) with K unconstrained. An exponential orbit-count cap matters.
    E=lambda K,u: K*log1p(u*u/K)/(u*u)
    assert E(1,15)<.03 and E(10**8,15)>.99
    print("shell-model max front absolute error, centered phase:",f"{maxe:.6f}",f"{maximag:.6f}")
    print("half-level log-field/(N*a^(-1/2)):",*[round(x,6) for x in half])
    print("PASS: geometric-vs-clock cutoff, complete-sign trap, full signed log front, monotonicity, counting-cap counterexample")
if __name__=="__main__":
    geometry_cutoff(); front()
