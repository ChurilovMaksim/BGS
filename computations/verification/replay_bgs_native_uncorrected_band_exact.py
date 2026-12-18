#!/usr/bin/env python3
"""Finite exact controls for the uncorrected-lift comparison; no native run."""
from collections import Counter
from fractions import Fraction as F
from math import lcm


def need(ok):
    if not ok:
        raise ArithmeticError("exact replay failed")


def mm(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def add(a, b):
    return tuple(tuple(x+y for x, y in zip(r, s)) for r, s in zip(a, b))


def scale(a, k):
    return tuple(tuple(k*x for x in r) for r in a)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def diagonal(*d):
    return tuple(tuple(d[i] if i == j else 0 for j in range(len(d)))
                 for i in range(len(d)))


def power(a, k):
    out = diagonal(*([1]*len(a)))
    for _ in range(k):
        out = mm(out, a)
    return out


def parity():
    e0 = diagonal(1, F(1, 5))
    e1 = ((0, 3), (2, 0))
    p = diagonal(1, -1)
    results = []
    for z in (F(3, 2), F(2), F(7, 3)):
        r0 = diagonal(*[1/(z-e0[i][i]) for i in range(2)])
        old = None
        for s in (1, 0, -2, 3):
            e = (e0, e1, diagonal(4+(s-1)*7, 5-(s-1)*2),
                 ((0, 8+(s-1)*6), (-3-(s-1)*11, 0)))
            r = [r0]
            for k in range(1, 4):
                zmat = diagonal(0, 0)
                for j in range(1, k+1):
                    zmat = add(zmat, mm(e[j], r[k-j]))
                r.append(mm(r0, zmat))
            for k in range(4):
                need(mm(mm(p, e[k]), p) == scale(e[k], (-1)**k))
                need(mm(mm(p, r[k]), p) == scale(r[k], (-1)**k))
            need(r[1][0][0] == r[3][0][0] == 0)
            if old is None:
                old = r[2][0][0]
            need(r[2][0][0]-old == (s-1)*7/(z-1)**2)
        results.append(str(old))
    return ",".join(results)


def similarity():
    u = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    ui = tuple(zip(*u))
    a = ((2, -3, 3), (1, 7, 4), (0, 9, -9))
    ad = [a]
    for _ in range(10):
        ad.append(mm(mm(u, ad[-1]), ui))
    zmat = diagonal(0, 0, 0)
    for t in (1, 2, 3, 4, 7, 11):
        x, avg = zmat, zmat
        for k in range(t):
            x = add(x, scale(ad[k], F(t-1-k, t)))
            avg = add(avg, scale(ad[k], F(1, t)))
        leading = add(add(mm(a, u), scale(mm(x, u), -1)), mm(u, x))
        need(leading == mm(avg, u))
    return 6


def nonnormal():
    v = diagonal(1, -1, 1)
    e = ((0, 3, 5), (1, 0, 8), (2, -1, 0))
    # (V+tE)^m mod t^3; exact coefficients, not a centered perturbation path.
    power_coeffs = [diagonal(1, 1, 1), diagonal(0, 0, 0), diagonal(0, 0, 0)]
    q = []
    for m in range(1, 13):
        r0, r1, r2 = power_coeffs
        power_coeffs = [mm(v, r0), add(mm(v, r1), mm(e, r0)),
                        add(mm(v, r2), mm(e, r1))]
        need(trace(power_coeffs[1]) == 0)
        exact = F(m, 2)*sum(trace(mm(mm(mm(e, power(v, k)), e),
                                      power(v, m-2-k)))
                             for k in range(m-1))
        need(trace(power_coeffs[2]) == exact)
        q.append(exact)
    return ",".join(map(str, q))


def clouds():
    l, m, n = 41, 6, 41**2
    j = n-l*m
    q = 100*lcm(2*j, 4*n, l)
    grid = [q*(2*k+1)//(2*j) for k in range(j)]
    count = 0
    for s in (0, 1, 2):
        shift = s*q//(8*n)
        cloud = [(q*k//l+a+shift*(1 if a >= m//2 else -1)) % q
                 for k in range(l) for a in range(m)]
        phases = grid+cloud
        need(len(set(phases)) == n)
        for t in range(1, l):
            hist = Counter(t*p % q for p in phases)
            # Exact exponent invariance under a full order-l root subgroup
            # implies sum of all exp(2*pi*i*t*p/q) is exactly zero.
            leap = t*(q//l)
            need(all(v == hist.get((x+leap) % q) for x, v in hist.items()))
            count += 1
        # The grid cancels when t=l; the cloud exponent field need not.
        need(len({l*p % q for p in cloud}) == m)
    return count


if __name__ == "__main__":
    print("parity fixture coefficients:", parity())
    print("similarity lengths:", similarity())
    print("nonnormal quadratic trace coefficients:", nonnormal())
    print("exact vanishing cloud traces:", clouds())
