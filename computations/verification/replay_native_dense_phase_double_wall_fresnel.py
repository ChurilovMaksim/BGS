#!/usr/bin/env python3
"""Outward rational check of the negative scalar two-wall Fresnel cell.

The physical chart, symbolic transfer, and signed orbit sum are not
tested by this finite arithmetic replay.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import factorial, isqrt

def si_bounds(x):
    N=90
    lo=sum(Q((-1)**n, (2*n+1)*factorial(2*n+1))*x**(2*n+1)
           for n in range(N))
    next_term=x**(2*N+1)/((2*N+1)*factorial(2*N+1))
    # Terms decrease geometrically from the omitted term onward.
    assert x < 35 and x*x < (2*N+2)*(2*N+3)
    return lo,lo+next_term

def main():
    q=10**22
    a=isqrt(2*q*q)
    ell=3+Q(2*a,q)
    eps=Q(2,q)
    assert (ell-3)**2 < 8 < (ell+eps-3)**2
    l1,u1=si_bounds(Q(1))
    l2,u2=si_bounds(ell)
    l3,u3=si_bounds(ell**2)
    # |Si'|≤1 for real argument; only the algebraic λ was rounded.
    e=2*ell*eps+eps**2+2*eps
    low=l3-2*u2+l1-e
    high=u3-2*l2+u1+e
    assert Q(-329428601219,10**12)<low<high<Q(-329428601218,10**12)
    print("Exact rational: -0.329428601219 < J_double_wall < -0.329428601218.")

if __name__=="__main__":
    main()
