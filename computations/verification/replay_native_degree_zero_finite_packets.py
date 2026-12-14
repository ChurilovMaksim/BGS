#!/usr/bin/env python3
"""Exact finite tests for packets, endpoint support, and geometric folding.

These integer/rational fixtures do not certify analytic asymptotics.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def add(v, w):
    return v[0] + w[0], v[1] + w[1]


def mul(c, v):
    return c * v[0], c * v[1]


def sig(v, w):
    return v[0] * w[1] - v[1] * w[0]


def act(v, j):
    a, b = v
    d = 1 if j >= 0 else -1
    for _ in range(abs(j)):
        a, b = 3*a + 2*d*b, 4*d*a + 3*b
    return a, b


def reduce(v, n):
    return v[0] % n, v[1] % n


def sign2(a, b):
    # Sign of a + b sqrt(2), by exact integer comparisons.
    if b < 0:
        return -sign2(-a, -b)
    if a >= 0:
        return int(a + b > 0)
    return 1 if 2*b*b > a*a else -1


zero = (0, 0)
unit = (1, 0)
identity = (zero, 0, 0)
bare = (zero, 1, 0)


def symbol():
    # Coefficients in (1/4000) Z[i] of TRACE-106 (5).
    r = {}
    for i, a in [(0, 2), (-7, -1), (7, -1)]:
        for j, b in [(0, 2), (-1, 1), (1, 1)]:
            r[i+j] = r.get(i+j, 0) + a*b
    g = {(-7, 0): (2000, 0), (7, 0): (2000, 0), zero: (-400, 0)}

    def put(v, c):
        g[v] = add(g.get(v, zero), c)

    for i, a in r.items():
        put((i, 0), (100*a, 0))
        for d in (-1, 1):
            put((i+d, 0), (0, -5*d*a))
            put((i, d), mul(a * (-1 if i % 2 else 1), (-3, -4*d)))
    g = {v: c for v, c in g.items() if c != zero}
    require(all(g[mul(-1, v)] == (a, -b) for v, (a, b) in g.items()),
            "ordinary kick Hermitian symmetry")
    require(sum(abs(a)+abs(b) for a, b in g.values()) < 8000, "kick norm")
    require(max(abs(a)+abs(b) for a, b in g) <= 9, "support radius")
    for j in (-1, 1):
        require(max(sum(map(abs, act(v, j))) for v in g) <= 63, "pulled radius")
    v = (9, 0)
    w = act(v, 1)
    require(g[v] == (0, 5) and w == (27, 36) and sig(v, w) == 324,
            "extreme symbol and bracket orientation")
    require(all(sign2(-y, 9-x) > 0 for x, y in g if (x, y) != v),
            "unique leading frequency")
    pairs = [(a, b) for a in g for b in g if add(a, act(b, 1)) == (36, 36)]
    require(pairs == [(v, v)], "no other bracket contribution")
    # f/pi = 2 sigma(v,Tv) g_v^2 at the exposed frequency.
    require(-2 * sig(v, w) * F(5, 4000)**2 == F(-81, 80000),
            "exact quadratic coefficient")
    require(4*10**9 * F(1, 10**16) < F(1, 10**6), "complex flow scale")
    require(200 * 10**32 <= 10**35 and 10**35*F(1, 10**80) < F(81, 80000),
            "Cauchy tail margin")
    require(3 * 4 * 10**20 * 10**4 < 10**80 and
            3 * 120 * (7+9) * 3**24 < 10**80, "ordered series margins")
    require(3 * 2 * 2 * 63 * 100 < 10**80, "integer endpoint tail margin")
    # Quadratic part of exp(X)exp(Y)exp(-X)exp(-Y).
    poly = {"": F(1)}
    for letter, direction in [("X", 1), ("Y", 1), ("X", -1), ("Y", -1)]:
        new = {}
        for mon, c in poly.items():
            for n, d in enumerate([1, direction, F(1, 2)]):
                z = mon + letter*n
                if len(z) <= 2:
                    new[z] = new.get(z, 0) + c*d
        poly = new
    require({k: v for k, v in poly.items() if v} == {"": 1, "XY": 1, "YX": -1},
            "noncommutative kick order")
    return len(g)


def word(*terms):
    # Exact semidirect phase: E_u M^j exp(pi i r/N).
    v, j, r = identity
    for w, k, t in terms:
        a = act(w, j)
        r += t - sig(v, a)
        v, j = add(v, a), j+k
    return v, j, r


def inverse(t):
    v, j, r = t
    return mul(-1, act(v, -j)), -j, -r


def flight(j):
    return zero, j, 0


def schedules():
    count = 0
    for m in range(3, 9):
        n = m + 1
        z = [(i*i+1, 3*i-2) for i in range(n)]
        mark = ((-2, 5), 0, 0)
        kick = ((2, -1), 0, 0)
        support = {1, 1 << m}
        for mask in range(1 << n):
            indices = [i for i in range(n) if (mask >> i) & 1]
            p = [i for i in indices if 2*i <= m]
            suffix = [i for i in indices if 2*i > m]
            factors = [(z[i], 0, 0) if i in indices else identity for i in range(n)]
            original = word(*(word(t, bare) for t in factors))
            left = word(*((act(z[i], i), 0, 0) for i in p))
            right = word(*((act(z[i], i-m), 0, 0) for i in suffix))
            tilde = word(inverse(bare), right, bare)
            require(original == word(left, flight(m), right, bare),
                    "ordered prefix and suffix")
            require(word(inverse(left), original, mark, left) ==
                    word(flight(n), tilde, mark, left), "trace cyclic integer lift")
            require(word(inverse(left), original, inverse(word(kick, bare)), left) ==
                    word(flight(m), right, inverse(kick), left), "adjoint insertion")
            # Laurent coefficients of the first phase.
            terms = {0: -1}
            for i in p + suffix:
                q = i if 2*i <= m else i-m
                terms[q] = terms.get(q, 0) + 1
            require((not any(terms.values())) == (mask in support),
                    "exact singleton endpoint cancellation")
            acc = 0
            flip = 0
            x = mask
            while True:
                sign = (-1)**(mask.bit_count()-x.bit_count())
                if x in support:
                    acc += sign
                else:
                    flip += sign
                if not x:
                    break
                x = (x-1) & mask
            predicted = (int(bool(mask & 1)) + int(bool(mask & (1 << m))))
            if mask:
                predicted *= (-1)**(mask.bit_count()-1)
            require(acc == predicted and acc+flip == int(not mask),
                    "exact-support inclusion-exclusion")
            if mask == 1 + (1 << m):
                require((acc, flip) == (-2, 2), "two-endpoint crossover")
            count += 1
    canonical = (1-F(1, 49)) * (F(56, 9)/(1-F(1, 7))
                 - F(32, 7)/(1-F(1, 343))
                 + (-440+F(280, 7**4))/(441*(1-F(1, 7**8))))
    require(canonical == F(187432, 114095), "bare seven-power constant")
    gamma = F(1, 2)-F(1, 10**50)
    residual = canonical - 8*gamma
    require(residual < -2 and -2*residual > 4, "literal complementary signs")
    return count


def two_markers():
    checks = 0
    for n in (3, 5, 9, 17):
        for v, a, b, d in product(product(range(-3, 4), repeat=2),
                [(-5, 1), (3, -4), (0, 0)], [(6, -2), (-1, 0), (0, 0)],
                product(range(2), repeat=2)):
            x = reduce(add(add(a, add(v, b)), mul(-n, d)), 2*n)
            # Direct row-zero exponent of W_-x W_a W_v W_b.
            y = 0
            direct = 0
            for i, j in (mul(-1, x), a, v, b):
                direct += i*(2*y+j)
                y += j
            require(y % n == 0, "row closure")
            formula = (-sig(a, b) + sig(v, add(a, mul(-1, b)))
                       + n*(n*d[0]*d[1] + sig(x, d)))
            require((direct-formula) % (2*n) == 0, "two static marker signs")
            checks += 1
    return checks


def alias(v, w, n):
    return (v[0]*w[1] + v[1]*w[0] + n*w[0]*w[1]) % 2


def in_strip(w, j):
    x, y = w
    # lambda^j = a + b sqrt(2)
    a, bb = act(unit, j)
    require(bb % 2 == 0, "quadratic coefficient")
    b = bb // 2
    return all(sign2(8 - d*2*x, -d*y) >= 0 and
               sign2(8*a - d*2*x, 8*b + d*y) >= 0 for d in (-1, 1))


def deck():
    total, matches, lifts, classes = 0, 0, 0, 0
    k = 15
    a, c = add(act(unit, k), (-1, 0))
    b, d = add(act((0, 1), k), (0, -1))
    det = a*d-b*c

    def adj(v):
        x, y = v
        return d*x-b*y, -c*x+a*y

    strips = {j: [w for w in product(range(-80, 81), range(-110, 111))
                  if in_strip(w, j)] for j in (1, 2)}
    for n in (3, 5, 9, 17, 19, 21):
        radius = (53*n)//100
        grid = list(product(range(-radius, radius+1), repeat=2))
        modes = {}
        for z in grid:
            modes.setdefault(reduce(z, n), []).append(z)
        require(max(map(len, modes.values())) <= 4, "bounded lift multiplicity")
        for j in range(1, 7):
            for x in grid:
                p = act(x, -j)
                for y in modes[reduce(p, n)]:
                    w = ((p[0]-y[0])//n, (p[1]-y[1])//n)
                    require(in_strip(w, j), "all shifted labels retained")
                    v = mul(-1, p)
                    require(act(v, j) == mul(-1, x) and
                            add(v, mul(n, w)) == mul(-1, y), "short segment fold")
                    direct = y[0]*y[1] + p[0]*(p[1]-2*y[1])
                    require((direct - n*alias(v, w, n)) % (2*n) == 0 and
                            alias(v, w, n) == alias(y, w, n), "noncentered alias phase")
                    matches += 1
                    lifts += int(max(map(abs, x+y)) > n//2)
        small = list(product(sorted({-radius, -1, 0, 1, radius}), repeat=2))
        for j, strip in strips.items():
            for x in small:
                tx = act(x, k-j)
                for y in set(small + modes[reduce(act(x, -j), n)]):
                    hits = []
                    z = add(y, mul(-1, tx))
                    for w in strip:
                        f, g = adj(add(mul(n, w), z))
                        total += 1
                        if f % det or g % det:
                            continue
                        v = (f//det, g//det)
                        require(act(v, j) == mul(-1, x), "bare long segment is zero")
                        hits.append(w)
                    p = act(x, -j)
                    predicted = [] if reduce(p, n) != reduce(y, n) else [
                        ((p[0]-y[0])//n, (p[1]-y[1])//n)]
                    require(hits == predicted, "all and only matching offsets")
        # Even far outside the marker box there are at most N^2 active classes.
        for j in (0, 1, 5):
            for x, y in [((n**4, -n**5), (0, 0)), ((7, 4), (13, -321)),
                         ((0, 0), (0, 0)), ((11, -9), (24, 3))]:
                seen = set()
                for v in product(range(n), repeat=2):
                    z = add(add(act(v, k), mul(-1, v)),
                            add(act(x, k-j), mul(-1, y)))
                    if reduce(z, n) != zero:
                        continue
                    w = (z[0]//n, z[1]//n)
                    cls = reduce(adj(w), abs(det))
                    require(cls not in seen, "injectivity of reachable classes")
                    seen.add(cls)
                    classes += 1
                require(len(seen) <= n*n, "global support cap")
    require(lifts > 0 and classes > 0, "nontrivial alias and tail examples")
    return total, matches, lifts, classes


def coarse():
    checked = 0
    for q in (3, 7, 9, 21, 25, 49):
        def order(t):
            r = 1
            while (reduce(act(unit, r), t) != unit or
                   reduce(act((0, 1), r), t) != (0, 1)):
                r += 1
            return r

        C = 1
        for p in (3, 5, 7):
            if q % p:
                continue
            r = order(p)
            a, c = add(act(unit, r), (-1, 0))
            b, d = add(act((0, 1), r), (0, -1))
            z = abs(a*d-b*c)
            require(z > 0, "hyperbolic adjugate")
            while z % p == 0:
                C *= p
                z //= p
        grid = list(product(range(q), repeat=2))
        image = grid
        for m in range(2*order(q)):
            fixed = [u for u, w in zip(grid, image) if u == w]
            b = gcd(C*m, q)
            require(all(reduce(mul(b, u), q) == zero for u in fixed),
                    "coarse graph kernel annihilator")
            for u in ((1, 0), (2, 3), (0, 7)):
                bad = sum(sig(u, v) % q == 0 for v in fixed)
                require(bad <= b*gcd(b, *u), "rank-one exceptional diagonal")
                checked += 1
            image = [reduce(act(v, 1), q) for v in image]
    return checked


if __name__ == "__main__":
    print("PASS exact packets: symbol=%d schedules=%d marker_phases=%d "
          "deck_equations=%d folds=%d noncentered=%d tail_classes=%d coarse=%d"
          % (symbol(), schedules(), two_markers(), *deck(), coarse()))
