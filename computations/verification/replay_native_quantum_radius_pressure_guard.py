#!/usr/bin/env python3
"""Rational pressure-gap checks conditional on the cited analytic disk and Fourier jet."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import isqrt
import json


def main():
    def atan_inv_bounds(k):
        a=sum(Q((-1)**j, k**(2*j+1)*(2*j+1)) for j in range(24))
        return a,a+Q(1,k**49*49)
    al,au=atan_inv_bounds(5)
    bl,bu=atan_inv_bounds(239)
    plo,phi=16*al-4*bu,16*au-4*bl
    assert Q(314159,100000)<plo<phi<Q(314160,100000)
    n=10**30
    r=isqrt(2*n*n)
    sr0,sr1=Q(r,n),Q(r+1,n)
    assert sr0**2<2<sr1**2
    # H=log(3+2 sqrt2)=2 atanh(1/sqrt2).
    z=sum(Q(1,(2*k+1)*2**k) for k in range(100))
    H0,H1=sr0*z,sr1*(z+Q(2,201*2**100))
    assert Q(1762,1000)<H0<H1<Q(1763,1000)
    V0,V1=[Q(62677248488,32000000)*p*p for p in (plo,phi)]
    assert Q(1933120,100)<V0<V1<Q(1933133,100)
    t=Q(1,10**80)
    e=Q(6,100)*Q(1,10**183)/(1-Q(1,10**61))
    Vt=V1*t*t
    cmin=H0-Vt/2-4*e
    cmax=H1+Vt/2+4*e
    assert Q(1762,1000)<cmin<cmax<Q(1763,1000)
    alo=(V0*t*t/8-3*e)/cmax
    ahi=(V1*t*t/8+3*e)/cmin
    assert 1370*t*t<alo<ahi<1372*t*t
    D0=(V0*t*t/32-3*e/2)/cmax
    D1=(V1*t*t/32+3*e/2)/cmin
    crossing=6*e/(V0*t*t-32*e)
    gap=(V1*t*t+32*e)/(2*cmin)*(crossing+D1)**2
    assert 0<gap<2*Q(1,10**212)
    assert Q(34265,100)*t*t<D0<D1<D1+gap<Q(34286,100)*t*t
    def bracket(l,u,k):
        lo=(l*10**k)//1
        hi=(u*10**k)//1+1
        return [lo,hi,-k]
    print(json.dumps({"unsupported_exponent_defect":bracket(D0,D1+gap,176),
                      "area_tilt_defect":bracket(alo,ahi,176),
                      "format":"[lower_integer,upper_integer,power_of_ten]",
                      "pressure_disk_assumed":True},sort_keys=True))


if __name__=="__main__":
    main()
