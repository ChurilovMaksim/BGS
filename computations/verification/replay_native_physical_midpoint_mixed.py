#!/usr/bin/env python3
"""J16-J19 exact mixed traces: independent finite Fourier inversion
and crossed integer winding row. Phases in units pi/N."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import lcm


def need(v, msg):
    if not v:
        raise ArithmeticError(msg)


def add(v, w):
    return v[0]+w[0], v[1]+w[1]


def neg(v):
    return -v[0], -v[1]


def s(v, w):
    return v[0]*w[1]-v[1]*w[0]


def t(v, j=1):
    x, y = v
    for _ in range(j):
        x, y = 3*x+2*y, 4*x+3*y
    return x, y


def solve(k, v):
    a, c = add(t((1, 0), k), (-1, 0))
    b, d = add(t((0, 1), k), (0, -1))
    return F(d*v[0]-b*v[1], a*d-b*c), F(a*v[1]-c*v[0], a*d-b*c)


def chars(k):
    u, v = solve(k, (1, 0)), solve(k, (0, 1))
    seen = set()
    todo = [(0, 0)]
    while todo:
        a = tuple(x % 1 for x in todo.pop())
        if a not in seen:
            seen.add(a)
            todo.extend([add(a, u), add(a, v)])
    need(len(seen) == 1/abs(s(u, v)), "group")
    return seen


def word(seq, v):
    phase = 0
    for p in seq:
        v = t(v)
        phase -= s(p, v)
        v = add(v, p)
    return phase, v


def gauge(x, v, eta, k):
    q = t(eta, k)
    return x-s(eta, v)+s(add(v, eta), q), add(v, add(eta, neg(q)))


def shifted(n, k, h, b, seq, v):
    eta = solve(k, t(neg(b), k-h))
    a = eta
    x = -2*s(eta, v)
    out = []
    for i, p in enumerate(seq, 1):
        a = t(a)
        if i == h:
            q = a
            a = add(q, b)
            x += s(a, q)+2*n*b[0]*b[1]-s(p, b)
        x -= 2*s(a, p)
        out.append(add(p, b) if i == h else p)
    y, u = word(out, v)
    z, r = gauge(*word(seq, v), eta, k)
    need(u == r and (x+y-z) % (2*n) == 0, "plane scalar")
    return out, x, eta, word(seq, v)


@lru_cache(None)
def matrix_trace(n, k, a, b):
    # Tr(W_(a,b) (sqrt(N) M)^k) as counts of roots of unity.
    z = Counter()
    r = pow(8, -1, n)
    def walk(x, y, d, p):
        if not d:
            z[p % (2*n)] += 1
            return
        for w in ([x] if d == 1 else range(n)):
            walk(x, w, d-1, p-2*r*(3*y*y-2*y*w+3*w*w))
    for x in range(n):
        walk(x, (x+b) % n, k, a*(2*x+b))
    return z


def trace(n, k, g, eta):
    x, (a, b) = gauge(*g[3], add(eta, g[2]), k)
    need(int(a) == a and int(b) == b, "compatibility")
    return x, matrix_trace(n, k, int(a) % (2*n), int(b) % (2*n))


def crossed(k, j, l, r, a, b, v):
    x = l[1]-r[1]
    for i in range(k):
        p, q = l[0][(i-j) % k], r[0][i]
        v = t(v)
        x += s(add(p, v), q)-s(p, v)
        v = add(v, add(p, neg(q)))
        if i+1 == j:
            x -= s(a, v)
            v = add(a, v)
    return x+s(v, b), add(v, neg(b))


def zero(n, sums):
    # Exact Galois norm-square sum by inclusion-exclusion over
    # primitive exponents, no floating-point comparison.
    d = lcm(*(x.denominator for x in sums))
    m = 2*n*d
    vals = [(int(x*d), y) for x, y in sums.items()]
    mob, q = {1: 1}, m
    for p in range(2, m+1):
        if not q % p:
            mob.update({p*r: -a for r, a in mob.items()})
            while not q % p:
                q //= p
        if q == 1:
            break
    total = 0
    for div, sign in mob.items():
        z = Counter()
        for x, y in vals:
            z[x % (m//div)] += y
        total += sign*(m//div)*sum(y*y for y in z.values())
    return total == 0


def main():
    tests = terms = 0
    for n, k, j in ((3, 3, 1), (7, 3, 1), (5, 4, 1), (3, 4, 2)):
        h = k//2
        a, b = (1, 0), (0, 0)
        l = shifted(n, k, h, (1, -1), [(i, 1-i) for i in range(k)], a)
        seq = [(2*i, i+2) for i in range(k)]
        r = shifted(n, k, h, (-2, 1), seq, b)
        v = (1, -1)
        f = add(crossed(k, j, l, r, a, b, v)[1], neg(v))
        b = tuple((x+n//2) % n-n//2 for x in f)
        r = shifted(n, k, h, (-2, 1), seq, b)
        w0 = tuple((x-y)//n for x, y in zip(f, b))
        sums = {w: Counter() for w in (w0, add(w0, (1, 0)), (0, 0))}
        group = chars(k)
        for eta in group:
            y, ly = trace(n, k, l, t(eta, j))
            x, rx = trace(n, k, r, eta)
            c = Counter()
            for u, i in ly.items():
                for v0, z in rx.items():
                    c[(u-v0) % (2*n)] += i*z
            for w, result in sums.items():
                # -J eta dot w = sigma(eta,w).
                offset = (y-x+2*n*s(eta, w)) % (2*n)
                for p, count in c.items():
                    result[(offset+p) % (2*n)] += count
            terms += 1
        end = crossed(k, j, l, r, a, b, (0, 0))[1]
        for w, result in sums.items():
            start = solve(k, add((n*w[0], n*w[1]), neg(end)))
            if all(x.denominator == 1 for x in start):
                phase, out = crossed(k, j, l, r, a, b, start)
                need(out == add(start, (n*w[0], n*w[1])), "deck")
                phase += n*(start[0]*w[1]+start[1]*w[0]+n*w[0]*w[1])
                result[phase % (2*n)] -= len(group)*n**k
            need(zero(n, result), (n, k, j, w, "mixed"))
            tests += 1
    print(f"PASS exact mixed decks={tests} character_products={terms}")


if __name__ == "__main__":
    main()
