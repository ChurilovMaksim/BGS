#!/usr/bin/env python3
"""Replay the literal native angular-transport guards for N=41^30,41^31."""
from fractions import Fraction as F
from math import isqrt

P = 41
LAMBDA = 10**18
J = 16
TAU = F(1, 10**80)
SIGMA = F(66037, 160000)
WIENER = F(1151, 1000)
SCALE = 10**100

def require(condition, label):
    if not condition:
        raise ArithmeticError(label)

def root_upper(x):
    x = F(x)
    return F(isqrt((x.numerator * SCALE**2) // x.denominator) + 1, SCALE)

def guard(n):
    p, ell, j = P, LAMBDA, J
    N = p**n
    T = 5 * N // p
    s = N * TAU
    r = p**(n // 2)
    require(T % 2 and 4*ell < T and T < 10**51, "cyclic and log guards")
    require(4*r*ell < T and 196*r*j < T, "regular nearest guards")
    require(150*s < F(1, 10), "ordered small generators")
    # log 10 < 7/3 gives log T < 119, log Lambda < 42.
    # log 3 < 11/10, pi > 3 give the low cap < 1/5.
    require((F(11,10)+F(1,j))/6 < F(1,5), "low interval cap")
    H = F(9,8) + 128*(n-1)
    G = F(9,8) + 32*(n-1)
    S = F(19,18) + F(8*8*14,6)*(n-1)
    S_l = F(19,18) + F(16,15)*(n-1)
    require(WIENER**2*(root_upper(2*H) +
            root_upper(2*G)*(1+F(6*ell,T))) < 180, "dynamic cap")
    require(2*WIENER**2*root_upper(2*S) < 252, "full static cap")
    require(2*WIENER**2*root_upper(2*S_l) < 22, "low static cap")

    h = s * root_upper(SIGMA*T/(8*ell))
    b = 150*s
    h2 = 180*s**2*T/(F(14,5)*ell)
    d2 = 2*b*h+b*s
    c = s+d2
    y = 180*s**2/10**9
    # The following costs are in Stark energy units, i.e. already multiplied by T.
    # Use the independent two-interval bound h2*(2*c+d2)+c*d2.
    dynamic = T*(2*b**3+2*b*h*h+4*b*b*h+h2*(2*c+d2)+c*d2)
    discard_y = T*y*root_upper(2*ell+1)
    bridge = 42*ell*s*root_upper(SIGMA*(2*ell+1)/T)

    v = s*root_upper(SIGMA*T*(2*ell+1))
    v_l = s*root_upper(SIGMA*T*(2*j+1))
    k = s*root_upper(SIGMA*T/(18*j))
    b_v = s*(ell+1)
    b_k = 2*s
    z = 137*s**2*T/4
    z_big = 252*s**2*T/4
    z_open = 5*z*ell*10**9/T
    z_total = z*root_upper(4*ell+1)
    z_low = z*root_upper(3)
    static = (2*(k*b_v+v*b_k)+z_open+
              k*z_big*root_upper(4*ell+1)+z_low+
              (z/4)*(2*v_l+3*z_total))

    # Unitary chord-arc: W1_cycles <= nuclear / 4.
    # The final Hermitian-to-bare term is <= v_l/(2*pi), use pi > 3.
    eta = (dynamic+discard_y+bridge+static)/4 + v_l/6
    cap = {30:F(81,10**10), 31:F(22,10**7)}[n]
    require(eta < cap, f"angular transport at n={n}")
    gap = F(36,41)-F(164,5)*cap
    gap_floor = {30:F(878048,10**6), 31:F(877976,10**6)}[n]
    require(gap > gap_floor, f"half-mean gap fraction at n={n}")
    # Output exact rationals, independently of platform float formatting.
    print(f"n={n}: eta < {cap}; half-mean adjacent gap fraction > {gap_floor}")

if __name__ == "__main__":
    for level in (30,31):
        guard(level)
