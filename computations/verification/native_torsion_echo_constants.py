#!/usr/bin/env python3
"""Exact arithmetic supporting scoped fixed-depth Weyl color comparison.

This does not test Egorov, the analytic fixed-set proof, or a spectral limit.
"""
from fractions import Fraction


P = 41
S = ((3, 4), (2, 3))
ST = ((3, 2), (4, 3))
I = ((1, 0), (0, 1))


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def mul(a, b, mod):
    return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2)) % mod
                       for j in range(2)) for i in range(2))


def mpow(a, exponent, mod):
    result = I
    while exponent:
        if exponent & 1:
            result = mul(result, a, mod)
        a = mul(a, a, mod)
        exponent //= 2
    return result


def vec(a, v):
    return tuple(sum(a[i][j]*v[j] for j in range(2)) for i in range(2))


def main():
    for ev in (37, 10):
        need((ev*ev - 6*ev + 1) % P == 0, "wrong eigenvalue")
        need(pow(ev, 5, P) == 1 and ev % P != 1, "wrong torsion order")
    for d in range(1, 11):
        mod = P**d
        period = 5 * P**(d-1)
        need(mpow(S, period, mod) == I, f"bare period at {d=}")
        for ell in (5, P):
            if period % ell == 0:
                need(mpow(S, period//ell, mod) != I,
                     f"nonminimal bare period at {d=}, {ell=}")
        shells = sum(Fraction(P**(2*r)-P**(2*r-2), 5*P**(r-1+2*d))
                     for r in range(1, d+1))
        expected = Fraction((P+1)*(P**d-1), 5*P**(2*d))
        need(shells == expected, f"bare shell mean at {d=}")

    v1, v2 = (9, 0), (8, 1)
    for v in (v1, v2):
        u = vec(ST, v)
        need(u[0] > 9 and u[1] > 1, f"Fourier support not separated: {v}")
    need((v1[0]*v2[1]-v1[1]*v2[0]) % P != 0,
         "two witness directions do not span")
    remainder = 5 * 7**5 * 400 * 3000 * (Fraction(7, 6)+Fraction(1, 2))
    need(remainder < 10**13, "five-step Taylor remainder budget")
    # Use π>3 in the smallest coefficient norm (|v|>8).
    need(Fraction(6*8, 800*7) > Fraction(8, 1000),
         "first-order Fourier guard")
    discrepancy = -(1 - Fraction(1, P**2))*Fraction(1, 5)*(
        Fraction(79, 100)*Fraction(363, 40))
    need(discrepancy == -Fraction(602217, 420250),
         "weighted bare/native discrepancy")
    print("Fixed-depth color constants: PASS; exact discrepancy", discrepancy)


if __name__ == "__main__":
    main()
