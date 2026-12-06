"""Exact flat-saddle Fourier, sheet, and singleton replay."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import comb, factorial


def mul(a, b, n):
    return [sum((a[j] * b[i - j] for j in range(i + 1)), Q(0))
            for i in range(n + 1)]


def binomial_power(power, n):
    if power >= 0:
        return [Q((-1)**i * comb(power, i)) if i <= power else Q(0)
                for i in range(n + 1)]
    return [Q(comb(i - power - 1, i)) for i in range(n + 1)]


def check_clock_polynomials():
    checked = 0
    for d in range(1, 14):
        for j in range(17):
            n = 29
            direct = [Q(comb(d + j + k - 1, d - 1) * comb(d + k - 1, d - 1))
                      for k in range(n + 1)]
            direct = mul(direct, binomial_power(2 * d - 1, n), n)
            derived = [Q(0)] * (n + 1)
            for k in range(d):
                c = comb(d + j - 1, d - 1 - k) * comb(d + k - 1, k)
                coeff = binomial_power(d - 1 - k, n - k)
                for i, value in enumerate(coeff):
                    derived[i + k] += c * value
            for i, (x, y) in enumerate(zip(direct, derived)):
                assert x == y, (d, j, i, x, y)
                checked += 1
    return checked


def check_sheets():
    checked = 0
    for r in [Q(1, 3), Q(2, 3), Q(3, 4), Q(7, 8), Q(49, 50)]:
        z, b = r * r, 1 - r * r
        for v in [r, 1 / r, Q(1, 2), Q(2, 3), Q(4, 3), Q(5, 4), Q(2)]:
            u = (1 + z - r * (v + 1 / v)) / b**2
            g = r * (1 / v - v) / b
            dg = -r * (1 / v**2 + 1) / b
            du = -r * (1 - 1 / v**2) / b**2
            assert g * g == 1 - 2 * (1 + z) * u + b*b*u*u
            assert b * v * du == g
            assert (1 + z - b*b*u - b*g) / (2*r) == v
            if v in (r, 1/r):
                assert u == 0
                assert g == (1 if v == r else -1)
            for j in range(1, 18):
                assert j * v**(j-1) / (b*j) * g == v**j * du
                checked += 1
    return checked


def check_singletons():
    checked = 0
    for p0 in range(1, 20):
        for l in range(22):
            ratio = Q(factorial(p0 + l - 1),
                      factorial(p0 - 1) * factorial(l))
            assert ratio == binomial_power(-p0, l)[l]
            checked += 1
    for s in [Q(2, 3), Q(9, 10), Q(99, 100)]:
        for e in [Q(-1, 100), Q(0), Q(1, 100)]:
            s_eff = s / (1 + s*e)
            assert 1/s_eff - (1+e) == 1/s - 1
            checked += 1
    return checked


if __name__ == "__main__":
    print({"clock_coefficients": check_clock_polynomials(),
           "sheet_identities": check_sheets(),
           "singleton_identities": check_singletons()})
