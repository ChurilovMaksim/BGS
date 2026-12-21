#!/usr/bin/env python3
"""Directed rational replay for the three literal punctured positional tubes.

The multicut analytic transport, exact Weyl model, and TRACE-826 are inputs;
this script independently checks their numerical guards and all final bounds.
No diagonalization, labels, clock averaging, or floating point are used.
"""

from fractions import Fraction as F
import json
from math import factorial, isqrt

P = 41
SQRT_SCALE = 10**160
PI_LO = F(157, 50)
PI_HI = F(22, 7)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sqrt_up(x):
    x = F(x)
    require(x >= 0, "positive square root")
    top = (x.numerator * SQRT_SCALE**2 + x.denominator - 1) // x.denominator
    root = isqrt(top)
    return F(root if root**2 == top else root + 1, SQRT_SCALE)


def pell_prime_check():
    a, b = 1, 0
    for _ in range(5):
        a, b = 3*a + 4*b, 2*a + 3*b
    require(17**2 % P == 2 and (3 + 2*17) % P == 37, "split prime")
    require((a, b) == (3363, 2378) and b % P == 0 and b % P**2 != 0,
            "Pell valuation onset")
    require(pow(37, 5, P) == 1 and 37 % P != 1 and 2 % P != 0,
            "Pell order mod 41")


def transport_upper(n, N, T, L):
    """Recalculate the numerical right side of the upstream multicut bound."""
    R = P**(n//2)
    require(T % 2 == 1 and 4*L < T and T < 10**51 and 4*R*L < T,
            "multicut dynamic size conditions")
    require(isqrt(L)**2 == L, "exact cutoff square root")
    a = F(1151, 1000)
    H, G = F(9, 8) + 128*(n-1), F(9, 8) + 32*(n-1)
    require(a**2*(sqrt_up(2*H) + sqrt_up(2*G)*(1 + F(6*L,T))) < 180,
            "multicut coarse arithmetic")
    s = F(N, 10**80)
    b = 150*s
    require(b < F(1,10) and 125*a < 150, "multicut dynamic norm guards")
    sigma = F(66037, 160000)
    kappa = s*s*T
    h = s*sqrt_up(sigma*F(T, 8*L))
    d2 = 2*b*h + b*s
    h2 = 180*s*s*T/F(14*L,5)
    e_dyn = T*(2*b**3 + 2*b*h*h + 4*b*b*h + h2*(2*(s+d2)+d2) + (s+d2)*d2)
    gamma = sqrt_up(sigma*kappa) + 180*kappa/isqrt(L)
    e_bridge = 42*L*gamma*sqrt_up(2*L+1)/T
    e_static = F(0)
    S = L
    while S:
        C = (S+15)//16 if S > 1 else 0
        require(0 <= C < S, "decreasing static cutoff")
        short = gamma*sqrt_up(2*C+1)
        long = gamma*sqrt_up(2*(S-C))
        gauge = gamma/PI_LO*(sqrt_up(F(1,2*C)) if C else 1)
        e_static += gauge*(2*short + long)
        S = C
    return (e_dyn + e_bridge + e_static)/4 + gamma/(2*PI_LO)


def sinc_lower_squared(k):
    x, offset = F(k, 4), F(k, 10**6)
    polynomial = sum(((-1)**j * x**(2*j+1) / factorial(2*j+1)
                      for j in range(32)), F(0))
    remainder = x**64 / factorial(64)
    lower = max(F(0), abs(polynomial) - remainder - offset)
    return (lower / (x + offset))**2


def check(n, L, delta, c, ipr_guard, punctured_guard):
    N, R = P**n, P**(n//2)
    T = 5*N//P
    require(T >= 10**6 and R*R <= N, "arcsin and denominator guards")
    require(transport_upper(n,N,T,L) < delta, "upstream angular arithmetic")
    K = 2*(P**9-1)
    require(P**9 > 16*1024**4 and P**(n-9)-2 > 4, "TRACE-826 threshold")
    require(F(1) + F(2,5) + F(1,25) + F(1,25) + F(1,10) == F(79,50),
            "kick norm constants")
    d_up = F(1,c*R)
    epsilon_d_sq = F((79*c)**2*N**3, 2500*10**160)
    require(epsilon_d_sq < F(1,25), "relative resolvent")
    decay = F(625,256)*(F(1,c)/(1-d_up)+F(2*(1+8*n),R))
    require(decay < ipr_guard, "IPR upper")
    S = F(0)
    for k in range(1,49):
        q = 1-2*PI_HI*k*delta
        require(q > 0 and 2*q**4 > F(1,N), "positive angular witness")
        S += 2*sinc_lower_squared(k)*(2*q**4-F(1,N))
    full = F(287,440)*(2-F(1,N)+S)
    pairs = 2*ipr_guard**2+2*ipr_guard/R
    ex = F(2*K*K,N)+4*K*(ipr_guard/R+F(1,N))
    punctured = full-pairs-ex
    late = F(410,157)*(1+F(1,10**12))+ex
    require(punctured > punctured_guard, "punctured lower")
    require(late < F(653,250), "late upper")
    return {"n":n, "tested_harmonics":48, "upstream_T_W1_upper":str(delta),
            "ipr_upper_over_sqrt_N":str(ipr_guard),
            "full_center_lower_floor_1e9":(full*10**9).__floor__(),
            "punctured_center_lower_over_N":str(punctured_guard),
            "own_cesaro_punctured_upper_over_N":"653/250"}


def main():
    pell_prime_check()
    for args in [(30,10**22,F(1345,10**12),3000000,F(82,10**8),F(15977,1000)),
                 (31,10**24,F(353,10**9),12000,F(204,10**6),F(15976,1000)),
                 (32,10**24,F(193,2000000),48,F(51,1000),F(157825,10000))]:
        print(json.dumps(check(*args), sort_keys=True))


if __name__ == "__main__":
    main()
