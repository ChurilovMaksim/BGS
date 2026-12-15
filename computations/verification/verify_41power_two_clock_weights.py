"""Exact finite arithmetic replay, not an operator or asymptotic proof."""
from collections import Counter
from fractions import Fraction as F

P = 41
TAX = 10**80
hits = Counter()


def need(condition, family):
    if not condition:
        raise ArithmeticError(family)
    hits[family] += 1


def mat_mul(a, b):
    return tuple(
        sum(a[2*i+k] * b[2*k+j] for k in range(2))
        for i in range(2) for j in range(2)
    )


s = (3, 4, 2, 3)
out = (1, 0, 0, 1)
for k in range(1, 6):
    out = mat_mul(out, s)
    a, b, c, d = out
    need(((a-1)*(d-1)-b*c) % P != 0 if k < 5
         else out == (3363, 4756, 2378, 3363), "matrix")
need(82**2-116*58 == -4, "matrix")


def divisor(m, n):
    if m % 5:
        return 1
    j, u = 1, m//5
    while j < n and u % 41 == 0:
        u //= 41
        j += 1
    return 41**j


# Exhaustive period checks for the entire potential nonzero support
# rectangle, not only the nonzero coefficients of the symbol.
for n in range(1, 5):
    N = P**n
    T = 5*N//P
    for q in range(-9, 10):
        for v in range(-1, 2):
            if (q, v) == (0, 0):
                continue
            x0, y0 = q % N, v % N
            x, y = x0, y0
            for j in range(1, T+1):
                x, y = (3*x+4*y) % N, (2*x+3*y) % N
                need(((x, y) == (x0, y0)) == (j == T), "orbit")
    for m in range(1, T+1):
        d = divisor(m, n)
        dual = 25*T-m
        need(divisor(dual, n) == d and (dual-m) % 2 == 1, "reflection")
        need(d == 1 or m % (5*d//P) == 0, "last_period")
        jordan = 1 + sum(
            (P**(2*j)-P**(2*j-2))
            for j in range(1, n+1) if m % (5*P**(j-1)) == 0
        )
        need(jordan == d*d, "jordan")

mass = F(0)
for k in range(11, 15):
    s = F(5*k, 41)
    need(F(5, 4) < s < F(7, 4), "canonical_mesh")
    mass += 16*(1-4*abs(s-F(3, 2)))**2
need(mass == F(142592, 6724), "canonical_mass")
need(mass*F(99, 100)**2 > 20, "canonical_bound")
need(F(1, 41)+2*F(40, 1681)+F(42, 205) < F(8, 15)**2, "smooth_bound")
need((F(8, 15)+F(1, 100))**2 < F(1, 3), "smooth_bound")
need(F(3, 80) < F(5, 82), "smooth_mesh")
need(abs(F(62, 41)-F(125, 82)) == F(1, 82) < F(1, 80), "smooth_mesh")
need(abs(F(63, 41)-F(125, 82)) == F(1, 82) < F(1, 80), "smooth_mesh")
limit = P**25
need(8*limit*limit < 36*TAX, "finite_tax")
need(4100*3**18 < 5*limit, "finite_tax")
need((1500*3**18)**2 < limit, "finite_tax")
for n in range(1, 26):
    N = P**n
    need(F(8, 3)-F(32, 3*N*N)+F(8, N**3) < 3, "finite_CUE")
    need(n == 1 or F(1)-F(40, N) >= F(40, 41), "finite_CUE")
print(sorted(hits.items()), sum(hits.values()))
