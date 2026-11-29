#!/usr/bin/env python3
"""Exact arithmetic for the even Pell return certificate (no large matrices).

The analytic proof supplies the Weyl identity, Duhamel estimate and the
probability bound. This replay checks their finite arithmetic inputs.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd, isqrt


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def literal_coefficients():
    # Fourier coefficients of r(q)=(1-cos(14 pi q))(1+cos(2 pi q)).
    r = defaultdict(Q)
    for k, a in ((0, Q(1)), (7, Q(-1, 2)), (-7, Q(-1, 2))):
        for l, b in ((0, Q(1)), (1, Q(1, 2)), (-1, Q(1, 2))):
            r[k + l] += a * b
    coeff = defaultdict(lambda: [Q(0), Q(0)])
    coeff[0, 0][0] -= Q(1, 10)
    for k in (-7, 7):
        coeff[0, k][0] += Q(1, 2)
    for k, a in r.items():
        coeff[0, k][0] += a / 10
        # 2i*sin(2 pi q) = e(q)-e(-q).
        coeff[0, k + 1][1] -= a / 200
        coeff[0, k - 1][1] += a / 200
        for l in (-1, 1):
            # 2 cos(2 pi p-alpha) has coefficients (-3 - 4i*l)/5.
            b = a * (-1 if k % 2 else 1) / 1000
            coeff[l, k][0] -= 3 * b
            coeff[l, k][1] -= 4 * l * b
    out = {}
    for label, value in coeff.items():
        pair = tuple(4000 * v for v in value)
        require(all(v.denominator == 1 for v in pair), 'coefficient denominator')
        if pair != (0, 0):
            out[label] = tuple(int(v) for v in pair)
    return out


def pell(k):
    u, v = 1, 0
    for _ in range(k):
        u, v = u + 2 * v, u + v
    return u, v


def block_square(coeff, N, size):
    by_label = defaultdict(lambda: [0, 0])
    for (a, b), (re, im) in coeff.items():
        for _ in range(size):
            a0, b0 = a % N, b % N
            parity = (b0 * ((a - a0) // N) + a0 * ((b - b0) // N)) % 2
            sign = -1 if parity else 1
            value = by_label[a0, b0]
            value[0] += sign * re
            value[1] += sign * im
            a, b = 3 * a + 4 * b, 2 * a + 3 * b
    return len(by_label), sum(re * re + im * im for re, im in by_label.values())


def direct_signed_trace_square(N, k):
    u, v = pell(2 * k)
    total = 0
    for a in range(N):
        for b in range(N):
            x = (u - 1) * a + 2 * v * b
            y = v * a + (u - 1) * b
            if x % N == 0 and y % N == 0:
                total += (-1) ** ((b * (x // N) + a * (y // N)) % 2)
    return total


def valuation2(x):
    return (x & -x).bit_length() - 1


def closed_signed_trace_square(N, k):
    u, v = pell(k)
    s = valuation2(N)
    if k % 2:
        return 0 if s == 1 else gcd(N, 2 * u)**2
    if s - valuation2(k) in (1, 2):
        return 0
    return gcd(N, 2 * v) * gcd(N, 4 * v)


def main():
    coeff = literal_coefficients()
    require(len(coeff) == 32 and (0, 0) not in coeff, 'literal support')
    require(all(a*a+b*b <= 100 for a, b in coeff), 'support radius')
    # Strict rational bound on the l1 mass: round each modulus upward.
    S = 10**6
    upper = sum(isqrt((x*x+y*y)*S*S)+1 for x, y in coeff.values())
    require(1000*upper < 1151*4000*S, 'coefficient mass')
    checks = 0
    for N in range(2, 66, 2):
        for k in range(1, 51):
            require(direct_signed_trace_square(N, k) ==
                    closed_signed_trace_square(N, k), 'signed trace formula')
            checks += 1
    N = 2 * pell(203)[0]
    require(N == 505200909329229109407039540510101653069230069294423132385919272505712293741678,
            'even Pell dimension')
    for size, pairs, sq in ((67, 2012, 442413708), (68, 2042, 449016896)):
        require(block_square(coeff, N, size) == (pairs, sq), 'block variance')
        require(100 * sq < 53**2 * 4000**2, 'block norm')
    tau = Q(1, 10**80)
    require(N * tau < Q(506, 100000), 'scaled coupling')
    commutator_tail = 6 * 2000 * N * tau**2 * 68**2 * 6**67
    require(commutator_tail < Q(1, 10**22), 'ordered product error')
    delta = 6 * Q(53, 10) * N * tau + commutator_tail
    require(delta < Q(161, 1000), 'normalized HS displacement')
    # cos(pi/5)=(1+sqrt(5))/4 < .81 since 56/25 is positive and (56/25)^2>5.
    require(Q(56, 25)**2 > 5, 'folding angular constant')
    void_lower = 1 - Q(1, 5) - Q(406, N) - delta**2 / (2 * Q(19, 100))
    require(void_lower > Q(73, 100), 'unit-window void probability')
    print(f'{checks} even signed traces; both exact block variances; void > 0.73')


if __name__ == '__main__':
    main()
