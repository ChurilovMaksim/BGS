#!/usr/bin/env python3
"""Rational Si/Cin-principal checks in the unit-radius cyclic-run formula."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math
from fractions import Fraction as F

def atan_inv(d):
    # The alternating arctan series with the first 100 terms.
    y=sum(F((-1)**n,(2*n+1)*d**(2*n+1)) for n in range(100))
    return y, y+F(1,201*d**201)

def kernels(x):
    # x = p/S > 0. Fixed-point enclosures of x^n/n! through n=512.
    p=x.numerator
    S=x.denominator
    D=10**150
    lo=hi=D
    l1=h1=l3=h3=0
    hl=hh=0
    for n in range(1,513):
        lo=lo*p//(S*n)
        hi=(hi*p+S*n-1)//(S*n)
        hl+=D//n
        hh+=(D+n-1)//n
        if n%2:
            u,v=lo//n,(hi+n-1)//n
            if n%4==1:
                l1+=u;h1+=v
            else:
                l1-=v;h1-=u
        else:
            u,v=lo*hl//(n*D),(hi*hh+n*D-1)//(n*D)
            if n%4==2:
                l3+=u;h3+=v
            else:
                l3-=v;h3-=u
    assert 0<x<104
    assert 104**513*10**120<math.factorial(513)
    # Si and int D(t)/t both have derivatives bounded by 1.
    # Incorporates endpoint uncertainty <10^-55 and alternating tails.
    e=F(1,10**54)
    return [(F(l,D)-e,F(h,D)+e) for l,h in [(l1,h1),(l3,h3)]]

def main():
    if not __debug__:
        raise RuntimeError("Do not use Python -O")
    lo,hi=atan_inv(5)
    a,b=atan_inv(239)
    pi,PI=16*lo-4*b,16*hi-4*a
    S=10**62
    rt=F(math.isqrt(2*S*S),S)
    RT=rt+F(1,S)
    u0=4*pi*rt
    u1=4*PI*RT
    v0=u0*(3+2*rt)
    v1=u1*(3+2*RT)
    # Conservative literal physical endpoint uncertainty (<10^-65):
    # c_a/(2sqrt(2)) differs from 1 by <=10^-136;
    # |q_a-(3+2sqrt(2))| <=10^-70.
    assert max(u1-u0,v1-v0)+F(1,S)+F(1,10**65)<F(1,10**55)
    x,y=[F(z*S//1,S) for z in (u0,v0)]
    A,B=kernels(x),kernels(y)
    I,J=[(b0-a1,b1-a0) for (a0,a1),(b0,b1) in zip(A,B)]
    f2=(2*I[0]/PI,2*I[1]/pi)
    f3=(6*J[0]/pi**2,6*J[1]/PI**2)
    assert F(21,1000)<f2[0]<f2[1]<F(22,1000)
    assert F(-79,1000)<f3[0]<f3[1]<F(-78,1000)
    for label,values in (('F2',f2),('F3',f3)):
        R=10**20
        print(label,(values[0]*R)//1,-((-values[1]*R)//1),"/",R)

if __name__=="__main__":
    main()
