#!/usr/bin/env python3
"""Finite algebra checks for K1-K13, using only exact rationals.

This is not a numerical test of the claimed asymptotic law. The
quadratic branch is the zero-kick limit: its cyclic Hessian and
Weyl gauges compute the same signed separated-pulse correction.
"""
from fractions import Fraction as F
from itertools import product


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


def add(v, w):
    return v[0]+w[0], v[1]+w[1]


def neg(v):
    return -v[0], -v[1]


def s(v, w):
    return v[0]*w[1]-v[1]*w[0]


def t(v, j=1):
    x, y = v
    d = 1 if j >= 0 else -1
    for _ in range(abs(j)):
        x, y = 3*x+2*d*y, 4*d*x+3*y
    return x, y


def resolvent(k, v):
    # (I-T^k)^(-1) v
    a, c = add((1, 0), neg(t((1, 0), k)))
    b, d = add((0, 1), neg(t((0, 1), k)))
    return F(d*v[0]-b*v[1], a*d-b*c), F(a*v[1]-c*v[0], a*d-b*c)


def mesh(k):
    h = k//2
    cols = [t(resolvent(k, v), h) for v in ((1, 0), (0, 1))]
    roots = t((1, 0), k)[0]+t((0, 1), k)[1]-2
    need(s(*cols) == F(-1, roots), "mesh determinant")
    for col in cols:
        need(max(map(abs, col))*5**h <= 4, "radius")
        need(all(w.denominator == 1 for w in add(t(col, k), neg(col))),
             "compatible")
    return 2


def center(v):
    return tuple((x+F(1, 2)) % 1-F(1, 2) for x in v)


def gauge(k, b):
    # General compatible shift, without a single privileged jump.
    # Work in units pi/N; the left side conjugates the WHOLE plane
    # word, the right side inserts one bounded seam on every date.
    h = k//2
    eta = center(resolvent(k, t(b, k-h)))
    th = eta
    a = left = (2, -3)
    x = 0
    y = -2*s(eta, left)
    for i in range(1, k+1):
        p = (3*i-2, 1-i*i)
        a = t(a)
        x -= s(p, a)
        a = add(p, a)
        q = t(th)
        th = center(q)
        jump = add(th, neg(q))
        need(max(map(abs, jump)) <= 4 and
             all(z.denominator == 1 for z in jump), "bounded seam")
        y += s(th, q)-2*s(th, p)-s(p, jump)
        left = t(left)
        y -= s(add(p, jump), left)
        left = add(add(p, jump), left)
    x += -s(eta, a)+s(add(eta, a), t(eta, k))
    need(eta == th and add(a, add(eta, neg(t(eta, k)))) == left,
         "same closed plane label")
    need(x == y, "same scalar")
    return k


def response(k):
    # Columns for the two unit pulses at zero in the cyclic Hessian.
    # (6 I - shift - inverse shift)d = f.
    rows = [[F(6*(i == j)-((j-i) % k in (1, k-1)))
             for j in range(k)] +
            [F(4*(i == 0)), F(3*(i == 0)-(i == 1))]
            for i in range(k)]
    for i in range(k):
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(k):
            if i != j and rows[j][i]:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    return [r[-2:] for r in rows]


def bare_phase(k, n):
    w = t(resolvent(k, n), k)
    return -s(w, t(w, k))


def pulses(k):
    cols = response(k)
    total = 0
    for N in (3, 5, 9):
        r = (N-1)//2
        for n in product((-r, 0, r), repeat=2):
            d = [x*n[0]+y*n[1] for x, y in cols]
            # Stationary action of one edge pulse, units pi/N.
            direct = ((4*n[0]+3*n[1])*d[0]-n[1]*d[1]-
                      3*n[1]**2-4*n[0]*n[1])/4
            need(direct == bare_phase(k, n), ("one pulse", N, k, n))
            for h in {1, k//2, k-1}:
                for v in ((1, 0), (0, -1), (-1, 1), (2, 1)):
                    w = t(v, -h)
                    # M^(k-h) E_v M^h E_n = M^k E_w E_n.
                    mixed = (bare_phase(k, add(n, w))-s(w, n)
                             -bare_phase(k, n)-bare_phase(k, v))
                    local = ((4*v[0]+3*v[1])*d[h]-v[1]*d[(h+1) % k])/2
                    expected = 2*s(t(resolvent(k, n), h), v)
                    need(mixed == local == expected,
                         ("two pulses", N, k, h, n, v))
                    if h == k//2:
                        need(abs(mixed)*5**h <= 40*N, "mixed decay")
                    total += 1
    return total


def main():
    dense = seams = mixed = 0
    for k in (3, 4, 5, 6, 9, 12, 17, 26, 42, 127, 211):
        dense += mesh(k)
        for b in ((1, 3), (10**40+3, -10**32+7), (-7**k, 2**k+1)):
            seams += gauge(k, b)
        if k <= 42:
            mixed += pulses(k)
    need(2*F(172, 1000) < 1 and (2**100)*7 < 5**100, "graph constants")
    for deg in (1, 5, 2401):
        loss = 4*deg+4
        gap = 1000*(deg+2)
        trunc = 20*(deg+2)
        cap = 3*(deg+2)
        need(-22*(gap-1-2*cap)+16*(2*trunc+1) < -200*(deg+2),
             "long compressed exponent")
        need(1-18*trunc+loss < -100, "summed relative truncation")
    print(f"PASS exact compatible_columns={dense} bounded_seams={seams} "
          f"signed_quadratic_mixed_pulses={mixed}")


if __name__ == "__main__":
    main()
