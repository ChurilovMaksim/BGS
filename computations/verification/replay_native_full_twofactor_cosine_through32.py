#!/usr/bin/env python3
"""Directed exact replay for the full-placement, all-label two-factor slice.

TRACE-990 supplies the analytic bare conductor factorization. This replay
checks its Pell onset and all finite constants in the literal resolvent,
cosine frame, terminal norm, and trace estimates. It uses no spectra,
diagonalization, floating point, or sampled physical clocks.
"""

from fractions import Fraction as F
import json
from math import factorial

P = 41
PI_HI = F(22, 7)
B_UP = F(329, 400)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def pell_onset():
    a, b = 1, 0
    for _ in range(5):
        a, b = 3*a + 4*b, 2*a + 3*b
    require(17**2 % P == 2 and (3 + 2*17) % P == 37, "41-adic split")
    require(pow(37, 5, P) == 1 and 37 % P != 1, "bare order")
    require((a, b) == (3363, 2378) and b % P == 0 and b % P**2 != 0,
            "first Pell conductor layer")


def anchor_bound():
    # b(theta) = -i B(exp(i theta)). All derivatives below are in radians.
    moments = [sum(s*(9-s)*s**(2*m+1) for s in range(1,9)) for m in range(64)]
    require(sum(s*(9-s) for s in range(1,9)) == 120,
            "absolute anchor mass")
    require(F(moments[0],120) == F(9,2), "anchor derivative")
    fac127 = factorial(127)
    den = 120*512**127*fac127
    coef = [(-1)**m*512**(126-2*m)*(fac127//factorial(2*m+1))*moments[m]
            for m in range(64)]
    best, best_j = -1, -1
    for j in range(1611):
        acc = 0
        for c in reversed(coef):
            acc = acc*j*j + c
        top = abs(j*acc)
        if top > best:
            best, best_j = top, j
    require(PI_HI*512 < 1610 and 8*1610 < 26*512, "Taylor radius and grid")
    require(26**128*10**20 < factorial(128), "Taylor remainder")
    require(best*10**6 < 817999*den, "exact Taylor grid value")
    require(F(817999,10**6)+F(9,2048)+F(1,10**20) < B_UP,
            "between-grid terminal bound")
    return best_j, best*10**8//den


def check(n, ceiling):
    N = P**n
    k_index = n//2 + 1
    R = P**(k_index-1)
    sqrt_N_up = R if n%2 == 0 else F(641,100)*R
    require(R**2 <= N <= sqrt_N_up**2, "square root enclosure")
    require(F(32,5)**2 < P < F(641,100)**2,
            "odd level square root margin")
    T = 5*N//P
    T_k = 5*R
    h = 8*T
    m = h-1
    J = m-1
    require(T % 2 == 1 and J == 8*T-2 and J > 2 and h-m == 1,
            "physical full placement")
    require((5*N-1) % 4 == 0 and (7*N+1) % 4 == 0,
            "literal integral anchors")
    require((7*N+1)//4-(5*N-1)//4 == (N+1)//2, "literal q")
    mass = 2*N*N-N
    require(mass % N == 0 and (mass//N)*R <= F(2,5)*N*T_k,
            "actual low-center rank bound")
    kick_up = 1 + F(4,10)+F(4,100)+F(4,100)+F(1,10)
    require(kick_up == F(79,50), "bare-to-literal kick guard")
    eps = 4*kick_up*N/10**80
    d_F = 3*eps
    require(T*d_F > 1000 and d_F < F(1,1000), "endpoint radius/damping")
    require(F(1,8*R) < F(1,1000) and eps*8*sqrt_N_up < 1,
            "middle Neumann condition")
    require(8*PI_HI*sqrt_N_up/J < F(1,1000), "sliding middle aperture")
    correction = 1 + F(1,10**6)
    d_denominator = 2-F(1,1000)
    rho_F_over_eps = F(27,4)*correction*(1+F(1,500))/d_denominator
    require(rho_F_over_eps < F(17,5), "endpoint prefactor")
    if n%2 == 0:
        require(eps*sqrt_N_up < F(33,2000) and T_k == 5*sqrt_N_up,
                "even level conductor and relative damping")
        rho_h_sqrt_N = F(250,217)**2*correction*F(21,5)/(8*d_denominator)
        rho_h_up, conductor_up = F(9,25), F(5)
    else:
        require(8*eps*sqrt_N_up < F(1,1000) and sqrt_N_up/T_k <= F(641,500),
                "odd level relative damping and conductor")
        require(T_k**2 < F(25,32)**2*N, "odd level conductor inverse")
        rho_h_sqrt_N = F(1000,999)**2*correction*F(10756,500)/(8*d_denominator)
        rho_h_up, conductor_up = F(27,20), F(25,32)
    require(rho_h_sqrt_N < rho_h_up, "middle prefactor")
    # Cosine positive clock frame <= 2 J rho_h. Use J <= 8T as envelope.
    bracket = 4*rho_h_up+F(2,5)*conductor_up
    cap = B_UP**2*F(544,41)*eps*sqrt_N_up*bracket
    require(cap < ceiling, "normalized full-placement strict cap")
    return {"n":n, "all_relative_phases":True, "all_labels":True,
            "terminal":"physical_or_frozen",
            "total_lag":"8T-1", "placements":"t=1,...,8T-2",
            "upper_envelope_floor_1e12":(cap*10**12).__floor__(),
            "strict_normalized_ceiling":str(ceiling)}


def main():
    pell_onset()
    j, max_floor = anchor_bound()
    print(json.dumps({"anchor_taylor_grid_peak_index":j,
                      "anchor_taylor_grid_peak_floor_1e8":max_floor},
                     sort_keys=True))
    for n, cap in [(30,F(734,10**8)),(31,F(3203,10**6)),(32,F(253,500))]:
        print(json.dumps(check(n,cap),sort_keys=True))


if __name__ == "__main__":
    main()
