#!/usr/bin/env python3
"""Independent exact finite constituent of heat-law audit a5a2e7b4, not the limit proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import comb
import json
from random import Random


def add(p,q):return [a+b for a,b in zip(p,q)]
def mult(p,c):return [c*a for a in p]
def derivative(p):return [j*p[j] for j in range(1,len(p))]+[Q(0)]


def covariant_heat(p,s,a):
    # Strip exp(a z - s*a^2/2). Generator = -(d^2+2a*d)/2 exactly, nilpotent on polys.
    out=p[:]; term=p[:]
    for i in range(1,len(p)):
        d=derivative(term); term=mult(add(derivative(d),mult(d,2*a)),-s/(2*i));out=add(out,term)
    return out


def translate(p,b):
    return [sum(p[j]*comb(j,r)*b**(j-r) for j in range(r,len(p))) for r in range(len(p))]


def gaussian_moments(p,s):
    # A_s z^k from direct imaginary Gaussian even moments.
    r=[Q(0)]*len(p)
    for n,v in enumerate(p):
        odd=1
        for k in range(n//2+1):
            if k:odd*=2*k-1
            r[n-2*k]+=v*comb(n,2*k)*(-s)**k*odd
    return r


def run():
    rng=Random(739826);idn=neg=0
    for n in range(1,13):
        for trial in range(11):
            p=[Q(rng.randrange(-7,8),rng.randrange(1,7)) for _ in range(n+1)];p[-1]=Q(1)
            for a in [Q(-9,7),Q(1,2),Q(0),Q(7,3)]:
                for s in [Q(0),Q(1,13),Q(3,5),Q(4)]:
                    F=covariant_heat(p,s,a);G=gaussian_moments(p,s)
                    assert F==translate(G,-s*a)
                    assert covariant_heat(F,-s,a)==p
                    assert covariant_heat(F,Q(1,11),a)==covariant_heat(p,s+Q(1,11),a)
                    if s*a:
                        assert F!=translate(G,s*a);neg+=1
                    idn+=3
    signs=0
    # Zero set transforms with the opposite sign of the argument: D=3/2, s=4/3 => shift -2.
    for D in [Q(-7,4),Q(9,8),Q(5)]:
        for s in [Q(1,9),Q(2,3)]:
            p=[Q(-3),Q(1)];F=covariant_heat(p,s,-D)
            assert -F[0]/F[1]==3-s*D;signs+=1
    return dict(exact_rational_generator_gauge_compositions=idn,reversed_sign_negative_controls=neg,zero_translation_checks=signs)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
