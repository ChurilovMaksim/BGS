"""Exact finite arithmetic for signed strict-plateau transport on 7^3,...,7^61.

No floating-point evaluation, no matrix diagonalization and no fixed-tau limit.
The ordered, spectral and integral inequalities are analytic inputs, not inferred
from this finite check.  Guards are active also under python -OO.
"""
from fractions import Fraction as Q
from math import gcd, isqrt


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def sqrt_up(n):
    r = isqrt(n)
    return r + int(r*r != n)


def four_r(j):
    return {0: 4, 1: 2, 6: -1, 7: -2, 8: -1}.get(abs(j), 0)


# 4000*c_{b,a}, in the periodic-label coordinates (a,b), before signs.
labels = {}
for a in (-1, 0, 1):
    for b in range(-9, 10):
        if a == 0:
            x = 2000 * (abs(b) == 7) + 100 * (four_r(b) - 4 * (b == 0))
            y = -5 * (four_r(b - 1) - four_r(b + 1))
        else:
            x, y = -3 * four_r(b), -4 * a * four_r(b)
        if x or y:
            labels[a, b] = x, y
large = {(0, -7), (0, 7)}
require(len(labels) == 32 and all(labels[h] == (1800, 0) for h in large),
        "two dominant harmonics")
require({h for h in labels if gcd(*h) % 7 == 0} == large, "7-content")
mass = {h: Q(sqrt_up((x*x + y*y) * 10**6), 4000000)
        for h, (x, y) in labels.items()}
require(sum(mass.values()) < Q("1.151"), "coefficient sum")
require(14 * Q(9, 20)**2 + Q(".251")**2 < Q("1.71")**2, "linear coefficient")

# Reproduce the p=7 coefficient of log_free_return_envelope_replay.cjs.
Z = 0
for u in labels:
    for v in labels:
        a, b = u
        d, e = v
        loss = 8 if u in large and v in large else 1
        D = gcd(a * e - b * d, a * d - 2 * b * e)
        root = Q(sqrt_up(3 * (3 * D + 4) * loss * 10**6), 3000)
        Z += 2 * mass[u] * mass[v] * root
require(Z < Q("51.893"), "quadratic coefficient")


def B(u):
    L = (u + 6) // 12
    value = 32 * (L - Q(12 * L**2, u) + Q(12 * L * (4 * L**2 - 1), u**2))
    b = {1: 280, 7: -440}[u % 12]
    require(value == Q(8 * u, 9) - Q(32, u) + Q(b, 9 * u**2), ("residue", u))
    return value


for u in [7**k for k in range(6)]:
    direct = sum(16 * max(0, u - 2 * abs(6 * s - 3 * u))**2 for s in range(u + 1))
    require(direct == B(u) * u**2, ("direct grid", u))
V0 = Q(48, 49) * (Q(56, 9) / (1 - Q(1, 7)) - Q(32, 7) / (1 - Q(1, 343))
                 + (-440 + Q(280, 7**4)) / (441 * (1 - Q(1, 7**8))))
require(V0 == Q(187432, 114095), "bare series")
A, Zmax = Q(".002375"), Q(".001287")
Vpartial = B(7)
for n in range(1, 62):
    N, T = 7**n, 3 * 7**(n - 1)
    if n > 1:
        increment = (B(N) - B(N // 7)) / 7**(2*n - 2)
        require(increment > 0, ("nested grid", n))
        Vpartial += increment
    require(Vpartial < V0, ("partial bare plateau", n))
    tiers = [(18 * 7**(n-2-v), 2*(v+1)) for v in range(n-1)] + [(2, 2*n), (1, 2*n+1)]
    require(sum(count for count, value in tiers) == T, ("sites", n))
    require(sum(count*value for count, value in tiers) == N, ("mass", n))
    require(sum(count*value**3 for count, value in tiers) == (26*N - 30*n - 23)//3
            == Q(26*N - 30*n - 23, 3), ("cube", n))
    require(sum(count*max(0, value-12) for count, value in tiers) * 7**6 <= N,
            ("excess", n))
    if n < 3:
        continue
    require(V0 + Q(8, 3*N) < Q("1.651"), ("bare upper", n))
    require(T >= 147 and 2*n+1 <= 123, ("tower", n))
    require(Q("1.71")**2 * Q(3, 7) * N**3 < A**2 * 10**160, ("a", n))
    require(Q("51.893")**2 * Q(24*(n+1), 49) * N**6 < Zmax**2 * 10**320, ("z", n))

require(sum(Q(2**j, [1, 1, 2, 6, 24, 120][j]) for j in range(6)) > 7,
        "log 7 < 2")
for mean, upper in [(Q(1, 2), ".51"), (Q(2, 5), ".41"), (Q(1, 3), ".35")]:
    require(mean + Q(1, 147) < Q(upper), ("clock mean", upper))
d2, d = Q(".000095"), Q(".00975")
beta, R = Q(".000026"), Q(".00054")
require(A*A + 26*A*Zmax + Q(11, 2)*Zmax**2 < d2 < d*d, "prefix")
require(Q(".51")*A*A + Q(".41")*26*A*Zmax + Q(".35")*Q(11, 2)*Zmax**2 <
        Q(3, 2)*beta, "bad probability")
require(beta + (61 + Q(1, 4))*A*A + 52*A*Zmax + Q(11, 2)*Zmax**2 < R, "tail first moment")
lo, hi = Q(333, 106), Q(355, 113)
c = 7*lo/6
require(32/c**2 < Q("2.4") and 16*Q(8, 3)*Q("2.4") < Q(72, 7)**2, "row integral")
require(24 + Q(8, 3)*123 <= 354 and 4*354*beta + Q(224, 9)*R < Q(".051"), "bad pairs")
require(7*hi/9 < Q("2.45") and 16*(3+3/c)/c**2 < Q("4.6"), "envelope derivative")
require(2*(2*Q("2.45") + Q("4.6")*(Q(1, 8)+Q(2, 25))) < Q("11.8"), "derivative sum")
require(2*Q("11.8")*3*d/4 < Q(".173"), "good envelopes")
require(16*(1+1/c)/c**2 < Q("1.52") and Q("1.52")*hi**2/4 < Q("3.76"), "odd sum")
require(Q("3.76")*(Q(49, 2)*12*d2 + Q(4*123, 7**6)) < Q(".121"), "good angles")
total = sum(map(Q, ("1.651", ".051", ".173", ".121")))
require(total == Q(499, 250) < 2, "actual plateau upper")
print(f"PASS dimensions=59 exponents=3..61 coefficients={len(labels)} bare={V0} upper={total}<2")
