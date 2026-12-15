#!/usr/bin/env python3
"""Finite geometry/exponent guards and numerical checks for growing AP gates.

Exact integer/Fraction checks have no dependencies. The separate SciPy
diagnostics collapse the Cartesian integral to one variable with Si.
They are not interval certificates or a proof of signed cancellation.
"""
from fractions import Fraction as F
from math import ceil, floor, log, pi, sin


def need(ok, scope):
    if not ok:
        raise ArithmeticError(scope)


def geometry():
    planar=nest=0
    for R in range(3,25):
        for U in range(2*R,4*R+1):
            for V in range(-2*R,6*R+1):
                D=U-V
                gd=abs(D)<R
                gv=abs(V)<R
                need(not (gd and gv),("disjoint gates",R,U,V))
                if gd:
                    need(V>R,("D gate narrow t denominator",R,U,V))
                if gv:
                    need(D>R,("v gate narrow s denominator",R,U,V))
                planar+=1
                dd=F(D,2)
                vv=F(V,2)
                if F(4,R)<=dd<F(R,2):
                    # Tight s and t bounds of the half-open tuned aperture.
                    s=F(3,4)/dd
                    t=F(1,4)/vv
                    need(gd and s<=F(R,4) and t<=F(R,4),
                         ("tuned subset of natural gate",R,U,V))
                    nest+=1
        need(R*(4*R)*F(R,2)*F(R,2)==R**4,("box volume",R))
    need(F(13,2)*F(1,100)-F(1,4)==F(-37,200),"box transfer exponent")
    need(F(9,2)*F(1,100)-F(1,4)==F(-41,200),"gate transfer exponent")
    need(F(363,1000)*F(2,100)==F(726,100000),"logarithmic compensation factor")
    need(F(2001,999)<5 and 6<25 and 6<25**2,"cone and Holder margins")
    return planar,nest


def diagnostics():
    from scipy.integrate import quad
    from scipy.special import sici

    def segmented(f,lo,hi,R):
        step=2/R**2
        points=[lo]+[j*step for j in range(floor(lo/step)+1,ceil(hi/step))
                    if lo<j*step<hi]+[hi]
        values=[quad(f,a,b,epsabs=5e-13,epsrel=5e-11)
                for a,b in zip(points[:-1],points[1:],strict=True)]
        need(sum(e for val,e in values)<5e-8,("diagnostic quadrature error",R))
        return sum(v for v,e in values)/pi**2

    for R in (3,5,10,20,40):
        K=pi*R**2/2

        def sinc(x):
            return K if x==0 else sin(K*x)/x

        def box(x):
            return sinc(x)*(sici(K*(2-x))[0]-sici(K*(1-x))[0])

        def gate(x):
            return sinc(x)*log((2-x)/(1-x))

        g=segmented(gate,-.5,.5,R)
        b=segmented(box,-1,3,R)
        print(f"diagnostic R={R} gate={g:.12f} box={b:.12f}")
    print(f"analytic gate reference log(2)/pi={log(2)/pi:.12f}")


if __name__=="__main__":
    planar,nest=geometry()
    print("exact doubled-coordinate gate cases",planar)
    print("exact tuned-gate nesting cases",nest)
    print("exact volume, transfer rates and logarithmic coefficient controls")
    print("PASS: geometric/algebraic guards only; diagnostics follow.")
    diagnostics()
