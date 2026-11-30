"""Exact small integer controls for the ramified toral return proof.

Exhaust all affine lines over the stated small rings, check larger primitive
charts with stratified valuations, and replay matrix and label periods for
four hyperbolic maps. These are finite controls, not an asymptotic proof.
"""

from fractions import Fraction
from itertools import product
from math import gcd


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def norm_points(delta, n):
    return [(x, y) for x, y in product(range(n), repeat=2)
            if (x*x - delta*y*y - 1) % n == 0]


def affine_controls():
    lines = charts = 0
    for p, a in [(3, 1), (3, 2), (3, 3), (3, 4), (5, 1), (5, 2), (7, 2)]:
        n = p**a
        for delta in (2, 3, 5, 7, 9, 25, 49):
            points = norm_points(delta, n)
            legendre = 0 if delta % p == 0 else (
                1 if pow(delta, (p-1)//2, p) == 1 else -1)
            expected = (2*p if not legendre else p-legendre) * p**(a-1)
            require(len(points) == expected, ("norm size", p, a, delta))
            for b, c in product(range(n), repeat=2):
                count = sum((c*(x-1) + b*y) % n == 0 for x, y in points)
                require(count <= 2*gcd(n, b), ("affine", p, a, delta, b, c))
                lines += 1
    for p, a in [(3, 5), (5, 4), (7, 3), (11, 3)]:
        n = p**a
        vals = sorted({0, 1, 2, n-1, *(p**v*k for v in range(a) for k in (1, 2))})
        for delta, b, c in product((2, p, p*p, p**3, p**4), vals, vals):
            if not b or gcd(gcd(b, c), p) != 1:
                continue
            q = b*b - delta*c*c
            count = sum(z*(2*b + q*z) % n == 0 for z in range(n))
            require(count <= 2*gcd(n, b), ("chart", p, a, delta, b, c))
            if gcd(n, q) > gcd(n, b):
                require(count == gcd(n, b), ("upper valuation", p, a, delta, b, c))
            charts += 1
    return lines, charts


def mv(a, x, n):
    return ((a[0]*x[0] + a[1]*x[1]) % n, (a[2]*x[0] + a[3]*x[1]) % n)


def period(s, n, start):
    x = start
    k = 0
    while True:
        x = mv(s, x, n)
        k += 1
        if x == start:
            return k
        require(k <= n*n, ("period", s, n, start))


def factors(n):
    p = 3
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        yield n


def kernel_factor(delta, n):
    out = Fraction(1)
    for p in factors(n):
        out *= 2 if delta % p == 0 else Fraction(p+1, p)
    return out


def order(s, n):
    from math import lcm
    return lcm(period(s, n, (1 % n, 0)), period(s, n, (0, 1 % n)))


def matrix_controls():
    periods = 0
    for s in [(3, 4, 2, 3), (5, 1, 4, 1), (8, 1, 7, 1), (10, 3, 3, 1)]:
        require(s[0]*s[3]-s[1]*s[2] == 1, ("determinant", s))
        tr = s[0]+s[3]
        m = gcd(s[0]-s[3], 2*s[1], 2*s[2])
        j = ((s[0]-s[3])//m, 2*s[1]//m, 2*s[2]//m, (s[3]-s[0])//m)
        delta = (tr*tr-4)//(m*m)
        for n in (3, 5, 7, 9, 15, 21, 25, 27, 35, 45, 49, 63, 75, 81, 117, 121):
            r = order(s, n)
            k = kernel_factor(delta, n)
            omega = sum(1 for _ in factors(n))
            require(r <= 2*n and r*2**(omega-1) <= n*k, ("order", s, n))
            for d in range(1, n+1):
                if n % d == 0:
                    g = n//d
                    require(r <= order(s, d)*g*kernel_factor(delta, g), ("kernel", s, n, d))
            for v in product(range(-5, 6), repeat=2):
                if v == (0, 0):
                    continue
                # Take the determinant over integers, not modulo n.
                q = v[0]*(j[2]*v[0]+j[3]*v[1])-v[1]*(j[0]*v[0]+j[1]*v[1])
                require(q != 0, ("nonzero determinant", s, v))
                g = gcd(n, q)
                ell = period(s, n, tuple(x % n for x in v))
                require(r % ell == 0 and r <= ell*g*kernel_factor(delta, g),
                        ("label period", s, n, v))
                periods += 1
    return periods


if __name__ == "__main__":
    affine, chart = affine_controls()
    print(f"PASS: {affine} affine lines, {chart} higher-modulus primitive charts, "
          f"{matrix_controls()} integer label periods")
