#!/usr/bin/env python3
"""Exact physical median, half-rank and optimal Kolmogorov constants.
Uses rational Machin/Cauchy brackets and integer square root only."""
import hashlib
import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import replay_edge_sine_variance as sine

atan_bounds, fixed, need = sine.atan_bounds, sine.fixed, sine.need


def sqrt_bounds(q,d=70):
    h=isqrt(q.numerator*10**(2*d)//q.denominator)
    out=Q(h,10**d),Q(h+1,10**d)
    need(out[0]**2<=q<out[1]**2,'integer square root')
    return out


def main():
    a,b=atan_bounds(Q(1,5),48);d,e=atan_bounds(Q(1,239),20)
    p0,p1=16*a-4*e,16*b-4*d
    q2=Q(3196587,160000);q3=Q(776607,400000000)
    rad=Q(1,10**9);ratio=Q(1,10**61)
    e2=Q(6,100)*2/rad**2*ratio/(1-ratio)
    e3=Q(6,100)*6/rad**3*ratio/(1-ratio)
    v0,v1=q2*p0**2-e2,q2*p1**2+e2
    k0,k1=q3*p0**3-e3,q3*p1**3+e3
    xlo,xhi=k0/(6*v1),k1/(6*v0)
    ylo=k0/(6*v1*sqrt_bounds(v1)[1]*sqrt_bounds(2*p1)[1])
    yhi=k1/(6*v0*sqrt_bounds(v0)[0]*sqrt_bounds(2*p0)[0])
    need(q3/(6*q2)==Q(258869,15982935000) and Q(5,100000)<xlo<xhi<Q(51,1000000),'signed median displacement')
    need(Q(1445,10**9)<ylo<yhi<Q(1446,10**9),'positive exact central rank coefficient')
    # The only other extrema of (1-x²)e^(-x²/2) lie at +-sqrt(3);
    # 2 exp(-3/2)<1 follows from exp(3/2)>1+3/2>2.
    need(1+Q(3,2)>2,'supremum is attained at zero')
    print(json.dumps(dict(status='PASS',bare_median_displacement_over_pi=str(-q3/(6*q2)),
      literal_unscaled_median_limit_outward=['-'+fixed(xhi,30,True),'-'+fixed(xlo,30)],
      literal_sqrtT_Kolmogorov_and_half_rank_limit_outward=[fixed(ylo,30),fixed(yhi,30,True)],
      non_claim='Constant/enclosure verification only; the symbolic first-order CDF expansion and semiclassical coupling are analytic inputs.',
      self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))


if __name__=='__main__':main()
