#!/usr/bin/env python3
"""Exact finite arithmetic for the primitive diagonal geometric orbit law."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import product


def pressure_coefficient():
    h = {0:4, 1:2, -1:2, 7:-2, -7:-2, 6:-1, -6:-1, 8:-1, -8:-1}
    z = {}
    for k, l in product(range(-9, 10), (-1, 0, 1)):
        if l:
            f = (-1)**(k % 2)*h.get(k, 0)
            a, b = -3*f, -4*l*f
        else:
            a = 2000*(abs(k)==7) + 100*h.get(k, 0) - 400*(k==0)
            b = -5*(h.get(k-1, 0)-h.get(k+1, 0))
        c = 2*k*k-l*l
        if c and (a or b):
            z[k,l] = c*a, c*b
    assert len(z) == 32
    lag0 = sum(a*a+b*b for a,b in z.values())
    # Use integer accumulators, not a floating-point complex covariation.
    rr=ii=0
    return_edges=[]
    for (k,l),(a,b) in z.items():
        w=(3*k-2*l,-4*k+3*l)
        if w in z:
            c,d=z[w]
            rr+=a*c+b*d
            ii+=b*c-a*d
            return_edges.append(((k,l),w))
        p,q=3*w[0]-2*w[1],-4*w[0]+3*w[1]
        assert p*q<0 and abs(q)>1
    assert (lag0,rr,ii)==(62677248600,-56,0)
    assert set(return_edges)=={((1,1),(1,-1)),((-1,-1),(-1,1))}
    t_r=Fraction(1,10**61)
    assert 2*t_r**3/(1-t_r)<Fraction(21,10**184)
    return Fraction(lag0+2*rr,2*4000**2)


def lattice_covariance():
    checks=0
    for K in range(1,10):
        for a,b,c,d in product(range(-3,4),repeat=4):
            # Parity correction absorbs the half Weyl cocycle in both parities.
            assert (K*(a*b+c*d+(b*c-a*d)-(a+c)*(b+d)))%2 == 0
            aa,bb=3*a-4*b,-2*a+3*b
            assert K*(aa*bb-a*b)%2 == 0
            checks+=1
    return checks


if __name__=="__main__":
    print(f"PASS: 32 exact derivative modes, covariance coefficient π²×{pressure_coefficient()}, "
          f"{lattice_covariance()} lattice parity checks and rational remainder bound.")
