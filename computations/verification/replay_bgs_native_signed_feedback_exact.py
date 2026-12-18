#!/usr/bin/env python3
"""Finite synthetic exact controls for the TRACE-848 signed response.

Arithmetic: Gaussian rationals, rational Taylor coefficients, integers.
No native spectrum, asymptotic estimate, or proof of a CLT is computed.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb, factorial


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


@dataclass(frozen=True)
class Z:
    r: Q = Q(0)
    i: Q = Q(0)

    def __add__(a, b):
        return Z(a.r + b.r, a.i + b.i)

    def __sub__(a, b):
        return Z(a.r - b.r, a.i - b.i)

    def __mul__(a, b):
        return Z(a.r * b.r - a.i * b.i, a.r * b.i + a.i * b.r)

    def scale(a, c):
        return Z(a.r * c, a.i * c)

    def conjugate(a):
        return Z(a.r, -a.i)

    def norm2(a):
        return a.r * a.r + a.i * a.i

    def quotient(a, b):
        return (a * b.conjugate()).scale(Q(1) / b.norm2())

    def power(a, n):
        out = ONE
        for _ in range(n):
            out = out * a
        return out


ZERO, ONE, I = Z(), Z(Q(1)), Z(Q(0), Q(1))


def integer(i):
    return Z(Q(i))


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def plus(a, b):
    return [[x + y for x, y in zip(ax, bx)] for ax, bx in zip(a, b)]


def scale(a, z):
    return [[z * x for x in row] for row in a]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), ZERO)


def times(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def star(a):
    return [[x.conjugate() for x in col] for col in zip(*a)]


def trace(a):
    return sum((row[i] for i, row in enumerate(a)), ZERO).scale(Q(1, len(a)))


def weight(m, n):
    t = Q(m, n)
    return 16 * max(Q(0), 1 - 4 * abs(t - Q(3, 2))) ** 2


def powers_and_taylor(u, a, end):
    n = len(u)
    da = times(scale(a, I.scale(Q(1, n))), u)
    d2a = times(scale(times(a, a), integer(-1).scale(Q(1, 2 * n * n))), u)
    p0, p1, p2 = eye(n), scale(u, ZERO), scale(u, ZERO)
    out = []
    for _ in range(end):
        p0, p1, p2 = (
            times(p0, u),
            plus(times(p1, u), times(p0, da)),
            plus(plus(times(p2, u), times(p1, da)), times(p0, d2a)),
        )
        out.append((p0, trace(p0), trace(p1), trace(p2)))
    return out


def check_trace_variations():
    # A has actual off-diagonal entries; the order-two test needs cotangent
    # divided differences, not just differentiated diagonal phases.
    lam = (ONE, I, integer(-1))
    u = [[lam[i] if i == j else ZERO for j in range(3)] for i in range(3)]
    a = [
        [ONE, Z(Q(1), Q(2)), Z(Q(2), Q(-1))],
        [Z(Q(1), Q(-2)), ZERO, Z(Q(1), Q(1))],
        [Z(Q(2), Q(1)), Z(Q(1), Q(-1)), integer(-1)],
    ]
    n = len(a)
    out = powers_and_taylor(u, a, 2 * n)
    require(a == star(a), "Hermitian fixture")
    require(times(u, star(u)) == eye(n), "unitary fixture")
    signed = direct_second = Q(0)
    for m, (um, p, q, s) in enumerate(out, 1):
        r = trace(times(a, um))
        require(q == I.scale(Q(m, n)) * r, "cyclic marked derivative")
        d = -2 * Q(m, n) * (p.conjugate() * r).i
        require(d == 2 * (p.conjugate() * q).r, "signed first derivative")
        signed += weight(m, n) * d
        direct_second += weight(m, n) * (4 * (p.conjugate() * s).r + 2 * q.norm2())
    require(signed == Q(320, 243), "nonzero sign and normalization")

    speeds = [a[j][j].r for j in range(n)]
    acceleration = [Q(0)] * n
    for j in range(n):
        for k in range(n):
            if k != j:
                cot = I * (lam[j] + lam[k]).quotient(lam[j] - lam[k])
                require(cot.i == 0, "real cotangent")
                acceleration[j] += cot.r * a[j][k].norm2() / n
    pair_second = Q(0)
    for j in range(n):
        for k in range(n):
            z = lam[j] * lam[k].conjugate()
            kp = sum(-weight(m, n) * Q(m, n) * z.power(m).i
                     for m in range(1, 2 * n + 1)) / n
            kpp = sum(-weight(m, n) * Q(m, n) ** 2 * z.power(m).r
                      for m in range(1, 2 * n + 1)) / n
            pair_second += (kpp * (speeds[j] - speeds[k]) ** 2
                            + kp * (acceleration[j] - acceleration[k])) / n
    require(pair_second == direct_second, "phase Hessian vs matrix polynomial")

    for depth in (1, 2, 3, 4, 7, 11):
        b = x = scale(a, ZERO)
        av = a
        for k in range(depth):
            b = plus(b, scale(av, ONE.scale(Q(1, depth))))
            x = plus(x, scale(av, ONE.scale(Q(depth - 1 - k, depth))))
            av = times(times(u, av), star(u))
        # X - Ad_U X = A - B.
        require(plus(x, b) == plus(a, times(times(u, x), star(u))), "coboundary")
        for um, _, _, _ in out:
            require(trace(times(b, um)) == trace(times(a, um)), "averaged signed marker")
    return signed, direct_second


def check_opposite_aliases():
    count = 0
    for m in (1, 2, 7, 11):
        # Independent m-step Rademacher centered increments of size c.
        # The arbitrary common drift 5*m cancels in the pair difference.
        c = Q(3, 2)
        for n in (41, 1681):
            law = [(5 * m + c * (2 * j - m), Q(comb(m, j), 2 ** m))
                   for j in range(m + 1)]
            for alias, expected_sign in ((0, 1), (Q(1, 2), -1)):
                exponent = Q(n) * alias
                carrier = (-1) ** int(2 * exponent)
                require(carrier == expected_sign, "odd raw-action carrier")
                moment = [sum(px * py * ((y - x) / n) ** k / factorial(k)
                              for x, px in law for y, py in law) for k in range(1, 5)]
                require(moment[0] == moment[2] == 0, "odd moments")
                second = -carrier * moment[1]
                fourth = carrier * moment[3]
                require(second == -expected_sign * m * c * c / n**2,
                        "opposite signed quadratic coefficients")
                require(fourth == expected_sign * m * (3 * m - 1) * c**4 / (6 * n**4),
                        "quartic finite coefficient")
                count += 1
    return count


def check_canonical_edge():
    count = 0
    coefficient = Q(256) * Q(7, 4) / 2
    require(coefficient == 224, "right edge prefactor without variance/pi")
    for n in (41, 41**2, 41**3, 41**5):
        edge = Q(7 * n, 4)
        endpoint = edge.numerator // edge.denominator
        require(edge - endpoint == Q(3, 4), "41-adic endpoint residue")
        for j in range(5):
            m = endpoint - j
            require(Q(m, n) >= Q(3, 2), "right tent half")
            require(n*n*weight(m, n) == 256 * (Q(3, 4) + j) ** 2,
                    "exact canonical right endpoint scaling")
            count += 1
    return count, coefficient


if __name__ == "__main__":
    d, h = check_trace_variations()
    aliases = check_opposite_aliases()
    edge, coefficient = check_canonical_edge()
    print(f"signed trace derivative: {d}; exact Hessian: {h}")
    print("log-depth identity: 6 finite averaging depths")
    print(f"opposite raw carriers: {aliases} exact pair-Taylor controls")
    print(f"canonical right edge: {edge} exact guards; prefactor {coefficient}/pi")
    print("Finite synthetic algebra only; no native run or limit.")
