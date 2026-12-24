#!/usr/bin/env python3
"""Exact rational certificate for the bare Gaussian half-clock seam coefficient.

This replay only certifies the numerical constant in the analytic theorem.
It neither tests the physical spectrum nor evaluates its early trace energy.
"""
from fractions import Fraction as F


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def sums(q, terms=10):
    power, denominator = F(1), F(1)
    g, s = F(1), F(0)
    for _ in range(terms):
        power *= q
        denominator *= 1-power
        term = power / denominator**2
        g += term
        s += term * (1-power)/(1-q)
    return g, s


def main():
    lo, hi = F(1715728752,10**10), F(1715728753,10**10)
    require(((3-lo)/2)**2 > 2 > ((3-hi)/2)**2, 'sqrt(2) enclosure')
    g0, s0 = sums(lo)
    g1, s1 = sums(hi)
    floor = lambda x: (x * 10**9).numerator // (x * 10**9).denominator
    require(floor(g0) == floor(g1) == 1305064010, 'G0 partial sum')
    require(floor(s0) == floor(s1) == 314800542, 'S partial sum')
    qcap = F(172,1000)
    require(hi < qcap and 1-qcap/(1-qcap) > F(79,100), 'infinite product lower bound')
    require(F(1,1)/F(79,100)**2 < 2, 'G tail coefficient')
    require(F(1,1)/(F(79,100)**2*(1-qcap)) < 3, 'S tail coefficient')
    gt = 2*qcap**11/(1-qcap)
    st = 3*qcap**11/(1-qcap)
    require(gt < F(1,10**8) and st < F(15,10**9), 'tail bounds')
    require(g0 > F(130506,100000) and s1+st < F(31481,100000), 'coarse G,S enclosure')
    require(2-8*(s1+st)/g0 > F(7,100), 'bare log slope')
    require(2-8*(s1+st)/g0-F(2,10**5) > F(69,1000), 'perturbed slope lower bound')
    print('PASS: exact rational bare slope > 0.07; with proved perturbation budget > 0.069')


if __name__ == '__main__':
    main()
