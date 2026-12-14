#!/usr/bin/env python3
"""Finite arithmetic for the two-circle formula; no analytic inference."""
from fractions import Fraction as Q
from math import comb, isqrt


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def curvature(sign):
    # cos(theta)=cos(7theta)=sign, sin(theta)=sin(7theta)=0.
    r2 = 49*sign*(1+sign)-(1-sign)*sign
    R2 = -49*sign*(1-sign)+(1+sign)*sign
    return -49*sign+Q(r2,10), Q(R2,100)


def constant(a,b):
    # Rational enclosure for mean (a+b cos t)^(-1/2).
    t = (b/a)**2
    z = sum(Q(comb(4*r,2*r)*comb(2*r,r),4**(3*r))*t**r for r in range(12))
    size = 10**30
    lo = z*z*size**2/a
    hi = (z+t**12/(1-t))**2*size**2/a
    v = isqrt(lo.numerator//lo.denominator)
    require(v*v<lo<hi<(v+1)**2,"strict 30-place bracket")
    return v


def check():
    require(curvature(1)==(-Q(196,5),Q(1,50)),"zero line")
    require(curvature(-1)==(Q(246,5),Q(49,50)),"pi line")
    a,b = curvature(1)
    c,d = curvature(-1)
    x,y = constant(-a,b),constant(c,d)
    require((x,y)==(159719149045524141048650657606,
                    142577095162296983097239478576),"curvature means")
    for j in (1,2):
        bound = (40*8**j+4*9**j+4*8**j)*Q(1,100)
        require(bound==[Q(388,100),Q(314,10)][j-1],"derivative budget")
    pi_lo = Q(314,100)
    z = pi_lo/7
    require(z-z**3/6>Q(43,100),"sin pi/7")
    z -= Q(1,10)
    require(z*z/2-z**4/24>Q(5,100),"other horizontal factor")
    require(Q(45,1000)/81>Q(5,10000),"odd branch displacement")
    require(Q(5,100)*2*(7*Q(5,10000))**2/10>Q(1,10**7),"vertical curvature")
    poly = [0]*8
    for j in range(4):
        for k in range(4-j):
            poly[2*(j+k)+1] += (-1)**(j+k)*comb(7,2*j+1)*comb(3-j,k)
    require(poly==[0,7,0,-56,0,112,0,-64],"sevenfold sine")
    require(sum(poly)==-1 and sum(j*v for j,v in enumerate(poly))==-49,
            "endpoint derivative")
    print("PASS exact circle coefficients, 30-place brackets, margins and P7")


if __name__=="__main__":
    check()
