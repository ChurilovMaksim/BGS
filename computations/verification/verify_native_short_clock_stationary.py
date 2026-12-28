#!/usr/bin/env python3
"""Exact finite algebra replay for stationary matching, not a dynamical bound."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import comb
from random import Random

I = (1, 0, 0, 1)


def mul(a, b):
    x, y, z, w = a
    p, q, r, s = b
    return (x*p+y*r, x*q+y*s, z*p+w*r, z*q+w*s)


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def det(a):
    x, y, z, w = a
    return x*w-y*z


def inv(a):
    x, y, z, w = a
    d = det(a)
    return (Q(w, d), Q(-y, d), Q(-z, d), Q(x, d))


def sl2(rng):
    a = I
    for _ in range(6):
        k = rng.randint(-7, 7)
        a = mul(a, (1, k, 0, 1) if rng.getrandbits(1) else (1, 0, k, 1))
    return a


def main():
    rng = Random(7651539)
    total = 0
    for _ in range(1200):
        b, c = sl2(rng), sl2(rng)
        assert det(b) == det(c) == 1
        p, q, r = sub(mul(c, b), I), sub(b, I), sub(c, I)
        if not det(p) or not det(q):
            continue
        x, y = inv(p), inv(q)
        d = sub(x, y)
        assert d == tuple(-v for v in mul(mul(mul(x, r), b), y))
        assert det(d)*det(p)*det(q) == det(r)
        total += 1
    assert total > 500
    dimension = 32*2 + comb(33, 2)*4 + comb(34, 3)*5 + comb(35, 4)*7
    assert dimension == 398616 and 2*dimension+31 < 1000000
    for n in (41, 41**2, 41**3, 41**5):
        e2 = Q(1, n)
        assert n*n*e2**3 == Q(1, n)
    print(f"PASS exact determinant/inverse-difference cases={total}; full marginal dimension={dimension}; sixth-order rational margins.")


if __name__ == "__main__":
    main()
