#!/usr/bin/env python3
"""Independent outward rational sign control of the unpadded 3-cycle kernel."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import factorial,isqrt

def atan_bounds(d,N):
    assert N%2==0
    l=sum(Q((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(N))
    return l,l+Q(1,(2*N+1)*d**(2*N+1))

def rounded(x,D):
    return Q(x.numerator*D//x.denominator,D)

def primitive_bounds(x):
    assert 0<x<105
    N=200
    H=Q(0)
    ans=Q(0)
    z=Q(1)
    for n in range(1,N+2):
        H+=Q(1,2*n-1)+Q(1,2*n)
        z*=x*x
        t=H*z/(2*n*factorial(2*n))
        if n==N+1:
            # Beyond this index the exact terms are decreasing.
            assert 2*105**2 < (2*n+1)*(2*n+2)
            return ans,ans+t
        ans+=(-1)**(n+1)*t

def si_bounds(x):
    assert 0<x<105
    N=220
    p=x
    ans=Q(0)
    for n in range(N+1):
        d=p/((2*n+1)*factorial(2*n+1))
        if n==N:
            assert x*x < (2*n+2)*(2*n+3)
            return ans,ans+d
        ans+=(-1)**n*d
        p*=x*x

def main():
    a,b=atan_bounds(5,100)
    c,d=atan_bounds(239,48)
    den=10**43
    pl=rounded(16*a-4*d,den)
    pu=rounded(16*b-4*c,den)+Q(1,den)
    r=isqrt(2*den*den)
    sl,su=Q(r,den),Q(r+1,den)
    ql,qu=3+2*sl,3+2*su
    Al,Au=4*pl*sl,4*pu*su
    Bl,Bu=ql*Al,qu*Au
    a,b=primitive_bounds(Al)
    c,d=primitive_bounds(Bl)
    # |primitive'(x)|=|sin x Si(x)-cos x Cin(x)|/x<=2.
    e=2*(Au-Al+Bu-Bl)
    lo,hi=6*(c-b-e)/pl**2,6*(d-a+e)/pu**2
    assert Q(-78138465,10**9)<lo<hi<Q(-78138463,10**9)
    assert Q(-7813846336531137733,10**20) < lo < hi < Q(-7813846336531137732,10**20)
    a,b=si_bounds(Al)
    c,d=si_bounds(Bl)
    e=Au-Al+Bu-Bl
    lo2,hi2=2*(c-b-e)/pu,2*(d-a+e)/pl
    assert Q(2121217325193251235,10**20) < lo2 < hi2 < Q(2121217325193251236,10**20)
    print("Exact rational at R=1: .02121217325193251235 < F2 < .02121217325193251236.")
    print("Exact rational at R=1: -.07813846336531137733 < F3 < -.07813846336531137732.")

if __name__=="__main__":
    main()
