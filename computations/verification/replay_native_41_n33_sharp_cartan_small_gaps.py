#!/usr/bin/env python3
"""Replay rational guards for the sharp native Cartan gap theorem.

The only dynamical input is TRACE-825, used as the rational deficit bound
0.0751. This script neither computes the trace nor uses native data.
"""

from fractions import Fraction as F


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def atan_bounds(x, terms=8):
    a = sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(terms))
    b = a + (-1)**terms * x**(2*terms+1) / (2*terms+1)
    return min(a, b), max(a, b)


a_lo, a_hi = atan_bounds(F(1, 5))
b_lo, b_hi = atan_bounds(F(1, 239))
D, pi_lo, pi_hi = F(41, 5), F("3.14159"), F("3.1416")
# Machin's identity with alternating arctan remainders.
check(pi_lo < 16*a_lo-4*b_hi < 16*a_hi-4*b_lo < pi_hi, "pi bounds")


def cost_lower(m, R):
    ans = F(0)
    for i in range(m):
        x = (2*i+1-m) * pi_lo * R / D
        check(abs(x) < pi_lo, "cosine Taylor interval")
        ans += x**2/2 - x**4/24 + x**6/720 - x**8/40320
    return ans


def verify_row(R, j, cap, g, ref, delta_guard, native_bit, ref_bit, gap):
    check(cap-1 < D/R < cap, "strict occupancy cap")
    check(F(1, 2) < (cap-1)*R/D < 1 < cap*R/D < 2,
          "last occupancy center and amplitude")
    check(1 < 2*j+1 and (2*j+1)*R < D, "secant slope in (0,1)")
    check(D-j*R > R, "intercell separation for equality configurations")

    u = D * (1-g)
    check(j < u < j+1, "positive interpolation weights")
    delta = ((j+1-u)*cost_lower(j, R) + (u-j)*cost_lower(j+1, R))/D
    check(F(".0751") < delta_guard < delta, "strict TRACE-825 implication")

    check((pi_hi*R)**2 < 6, "positive decreasing sinc minorant")
    q = (F(1), F(-1, 6), F(1, 120), F(-1, 5040))
    integral = sum(-qa*qb*pi_hi**(2*(a+b))*R**(2*(a+b)+1)/(2*(a+b)+1)
                   for a, qa in enumerate(q) for b, qb in enumerate(q) if a+b)
    check(0 < integral < ref, "exact forward pair bound")

    check(R*(1-g) == native_bit and R*(1-ref) == ref_bit,
          "binary expectation thresholds")
    check(ref_bit-native_bit == gap, "binary discrepancy")


verify_row(F(1, 2), 4, 17, F(".42129"), F(".11317"), F(".07510263"),
           F(".289355"), F(".443415"), F(".154060"))
verify_row(F(7, 10), 3, 12, F(".53297"), F(".26130"), F(".07510287"),
           F(".326921"), F(".517090"), F(".190169"))
check(2*F(".42129") == F(".84258"), "native ordered pair lower threshold")
check(2*F(".11317") == F(".22634"), "CUE ordered pair upper threshold")
check(F(".84258")-F(".22634") == F(".61624"), "ordered pair discrepancy")
print("PASS: native Cartan packing and exact CUE/Sine_2 references at R=1/2, 7/10.")
