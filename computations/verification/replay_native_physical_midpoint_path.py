#!/usr/bin/env python3
"""Exact companion to the physical midpoint holonomy proof.

One arbitrary path per two ordered words is compared on the integer
winding cover and in the periodically gauged modular representation.
A second guard checks rational exponents. A numerical unitary toy
checks the infinite-product order on matched finite windows; it is
not an asymptotic computation for the physical map.
"""
import cmath
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt


def check(ok, where):
    if not ok:
        raise ArithmeticError(where)


def add(v, w):
    return v[0]+w[0], v[1]+w[1]


def neg(v):
    return -v[0], -v[1]


def j(v):
    return v[1], -v[0]


def dot(v, w):
    return v[0]*w[0]+v[1]*w[1]


def sig(v, w):
    return dot(v, j(w))


def T(v, count=1):
    x, y = v
    for _ in range(count):
        x, y = 3*x+2*y, 4*x+3*y
    return x, y


def L(v, count=1):
    x, y = v
    for _ in range(count):
        x, y = 3*x-4*y, -2*x+3*y
    return x, y


def fixed(A, k, v):
    # Solve (A^k-I)x=v over the rationals using columns.
    a, c = add(A((1, 0), k), (-1, 0))
    b, d = add(A((0, 1), k), (0, -1))
    return F(d*v[0]-b*v[1], a*d-b*c), F(a*v[1]-c*v[0], a*d-b*c)


def cycle(k, h, ell):
    d = j(ell)
    theta = [fixed(T, k, T(d, k-h))]
    for i in range(1, k+1):
        theta.append(add(T(theta[-1]), neg(d) if i == h else (0, 0)))
    check(theta[0] == theta[-1], "return")
    return theta


def center(v, n):
    t = tuple((x+n//2) % n-n//2 for x in v)
    w = tuple((x-y)//n for x, y in zip(v, t))
    sign = n*((t[0]*w[1]+t[1]*w[0]+n*w[0]*w[1]) % 2)
    return t, sign


def signed_paths():
    # Phases in units pi/N. p,q are independent integer frequencies
    # from the two shores of one physical kick, including aliases.
    count = aliased = frac = 0
    for n in (3, 5, 9):
        labels = list(product(range(-n//2+1, n//2+1), repeat=2))
        for k, h in ((4, 2), (5, 1), (7, 3), (10, 8)):
            for ell in ((0, 1), (3, -2), (-4, -5)):
                theta = cycle(k, h, ell)
                b = neg(j(ell))
                W = tuple(dot(ell, j(L(fixed(L, k, neg(j(w))), h)))
                          for w in ((1, 0), (0, 1)))
                for a, code in (((1, -1), 0), ((-1, 0), 1), ((0, 1), 2)):
                    # Compress consecutive ordered multiplications to
                    # their sum: internal phases are common to both sides.
                    shifts = [((3*i+code, -i*i-1), (-2*i, code+2*i))
                              for i in range(1, k+1)]
                    if code == 0:
                        shifts = [((0, 0), (0, 0))]*k
                    for v in labels:
                        t = add(a, v)
                        lift = -sig(a, v)
                        u, err = center(t, n)
                        finite = lift+err+2*dot(j(theta[0]), a)
                        for i, (p, q) in enumerate(shifts, 1):
                            t = T(t)
                            lift += -sig(p, t)+sig(add(p, t), q)
                            t = add(add(p, t), neg(q))
                            u, err = center(T(u), n)
                            finite += err+2*dot(j(theta[i]), add(p, neg(q)))
                            if i == h:
                                # D_b W_u D_b^*: the raw signs cancel.
                                finite += -sig(b, u)+sig(add(b, u), b)
                            finite += -sig(p, u)+sig(add(p, u), q)
                            u, err = center(add(add(p, u), neg(q)), n)
                            finite += err
                        ap, _ = center(add(t, neg(v)), n)
                        end = add(t, neg(ap))
                        w = tuple((x-y)//n for x, y in zip(end, v))
                        dl = dot(W, w)
                        z, err = center(end, n)
                        check(z == v, "integer diagonal")
                        lift += sig(t, ap)+err+2*n*dl
                        finite += sig(u, ap)-2*dot(j(theta[0]), ap)
                        z, err = center(add(u, neg(ap)), n)
                        check(z == v, "finite diagonal")
                        finite += err
                        check((lift-finite) % (2*n) == 0,
                              (n, k, h, v, ell, a, ap, "winding"))
                        count += 1
                        aliased += int(w != (0, 0))
                        frac += int(dl.denominator != 1)
    check(count == 4140 and aliased > 4000 and frac > 1000,
          (count, aliased, frac))
    return count, aliased, frac


def exponents():
    lo, hi, growth = F(33, 100), F(66, 100), F(1001, 1000)
    def rate(s, r):
        return r*(s*growth-1)
    for d in (3, 5):
        check(rate(d, hi)-(d-1) < -F(67, 100), ("J12", d))
    a = max(rate(F(17, 8), lo), rate(F(33, 8), lo)-2)
    c = max(rate(1, hi), rate(3, hi)-2)
    check(a < F(373, 1000) and c < F(1, 1000), "J13")
    check(-1+a+c < -F(626, 1000), "J7")
    check(rate(2, hi)-2 < -F(1338, 1000), "J6")
    check(min(2*lo, hi, 1-a-c)-F(1, 2) > F(1, 10), "J4-J5")


def mm(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def op(a, b, z=1):
    return [[x+z*y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(a, z):
    return [[z*x for x in r] for r in a]


def adj(a):
    return [[x.conjugate() for x in c] for c in zip(*a)]


def distance(a, b):
    return max(abs(x) for r in op(a, b, -1) for x in r)


def numerical(n):
    def e(t):
        return cmath.exp(2j*pi*(float(t) % 1))
    def weyl(v):
        a, b = v
        return [[e(F(a*(2*x+b), 2*n)) if y == (x+b) % n else 0
                 for y in range(n)] for x in range(n)]
    def raw(v):
        return scale(weyl(v), (-1)**(v[0]*v[1]))
    def kick(theta):
        g = scale(eye, 0)
        for v, c in (((1, 0), .3), ((0, 1), .2j), ((1, -1), -.11)):
            a = scale(weyl(v), c*e(dot(j(theta), v)/n))
            g = op(g, op(a, adj(a)))
        part = out = eye
        for r in range(1, 30):
            part = scale(mm(g, part), .09j*n/r)
            out = op(out, part)
        return out
    def power(m):
        a = eye
        for _ in range(abs(m)):
            a = mm(U if m > 0 else adj(U), a)
        return a
    def build(ell, low, high, th):
        v = neg(j(ell))
        a = direct = eye
        for t in range(low, high+1):
            f = mm(kick(th(t)), raw(v) if t == 0 else eye)
            direct = mm(mm(f, M), direct)
            a = mm(mm(power(-t), mm(mm(f, adj(K)), power(t))), a)
        error = distance(direct, mm(power(high), mm(a, power(1-low))))
        return a, error
    def profile(ell, t):
        x, y = j(ell)
        sign = 1 if t < 0 else -1
        factor = sign*(3+2*sqrt(2))**(-abs(t))/2
        return factor*(x+sign*y/sqrt(2)), factor*(y+sign*x*sqrt(2))
    eye = weyl((0, 0))
    r = pow(8, -1, n)
    M = [[e(F(-r*(3*x*x-2*x*y+3*y*y), n))/sqrt(n)
          for y in range(n)] for x in range(n)]
    K = kick((0, 0))
    U = mm(K, M)
    errs = [distance(mm(U, adj(U)), eye)]
    for ell in ((1, 0), (-1, 1), (3, -2)):
        a, err = build(ell, -4, 5, lambda t: profile(ell, t))
        ap, ep = build(L(ell), -5, 4, lambda t: profile(L(ell), t))
        errs.extend((err, ep, distance(ap, mm(mm(U, a), adj(U)))))
        for k, h in ((5, 2), (7, 1), (8, 4)):
            th = cycle(k, h, ell)
            _, err = build(ell, 1-h, k-h, lambda t: th[t+h])
            errs.append(err)
    check(max(errs) < 1e-11, ("matrix order/covariance", n, max(errs)))
    return len(errs)


def main():
    c, a, f = signed_paths()
    exponents()
    matrices = sum(numerical(n) for n in (3, 5, 7))
    print(f"PASS paths={c}, nonzero_decks={a}, fractional_modes={f}, "
          f"matrix_guards={matrices}, exponents=exact")


if __name__ == "__main__":
    main()
