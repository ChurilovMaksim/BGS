#!/usr/bin/env python3
"""Exact finite guards for the sharp metric matching argument M1--M8.

Only integers. M3: every nonempty subset of the four-bit cube for the
Hellinger path bound; every six-fold product of quarter-Bernoulli biases
for the good-column identity; all rectangles on the three-bit cube for
the high-moment transfer, with nonconstant unit row and column phases.
M7--M8: elementary mixed-phase, integer marker and certification checks.

These are tests of the finite mechanisms. They do not verify asymptotic
pressure, hyperbolicity, the physical substitution or a trace estimate.
The portal-flow algorithm has a separate replay.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
from itertools import product


def mul(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c


def norm(x):
    return x[0]**2 + x[1]**2


def unit(i):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[i % 4]


def wave(j, degree):
    """5^degree * exp(i*j*theta), theta = atan(3/4)."""
    assert abs(j) <= degree
    z = 5**(degree-abs(j)), 0
    for _ in range(abs(j)):
        z = mul(z, (4, 3 if j > 0 else -3))
    assert norm(z) == 25**degree
    return z


def cube(n):
    return list(product((-1, 1), repeat=n))


def subsets(n):
    for mask in range(1, 1 << n):
        yield [j for j in range(n) if mask >> j & 1]


def hellinger():
    n = 4
    count = prefixes = paths = 0
    for B in subsets(1 << n):
        count += 1
        height = {0: 0}
        for d in range(n):
            counts = Counter(b >> (n-d-1) for b in B)
            new_height = {}
            for j, h in height.items():
                a, b = counts[2*j], counts[2*j+1]
                total = a + b
                bad = 4 * min(a, b) < total
                # (sqrt(a/t)+sqrt(b/t))/sqrt(2) <= 99/100 at a bad step.
                u = 99 if bad else 100
                assert 4*a*b*100**4 <= (total*(2*u*u-100**2))**2
                prefixes += 1
                if a:
                    new_height[2*j] = h + bad
                if b:
                    new_height[2*j+1] = h + bad
            height = new_height
        assert set(height) == set(B)
        paths += len(B)
        # E[(100/99)^bad * sqrt(|B|/2^n)] <= 1.
        num = sum(100**h * 99**(n-h) for h in height.values())
        assert num*num <= len(B)*(1 << n)*99**(2*n)
    print("Hellinger: sets, prefixes, paths", count, prefixes, paths)


def columns():
    # 0.75 - 0.75^3/3 < theta < same + 0.75^5/5, hence ceil(theta^-2)=3.
    lo, hi = 3120, 3363
    assert 3*lo**2 > 5120**2 and 2*hi**2 < 5120**2
    eps = (1, 1, 1, -1, -1, -1)
    cols = {}
    for row in cube(6):
        c = wave(sum(x*y for x, y in zip(eps, row)), 6)[0]
        cols[row] = c*c
    good = total = 0
    for bias in product(range(5), repeat=6):
        total += 1
        lhs = 0
        for row, cc in cols.items():
            w = 1
            for b, x in zip(bias, row):
                w *= b if x == 1 else 4-b
            lhs += w*cc
        # Direct conditional sum agrees with (1 + Re E exp(2i phase))/2.
        z = (1, 0)
        for b, s in zip(bias, eps):
            z = mul(z, (28, s*(2*b-4)*24))
        den = 100**6
        assert 2*lhs == den + z[0]
        if sum(1 <= b <= 3 for b in bias) >= 3:
            assert 5*lhs <= 3*den
            good += 1
    print("Columns: all, >=3 interior, mean-square bound 3/5", total, good)


def moments():
    n = 3
    signs = (1, -1, 1)
    points = cube(n)
    V = [(b*b + 3*b + 1 + b//2) % 4 for b in range(8)]
    U = [(a*a + a//3 + 1) % 4 for a in range(8)]
    triples = {}
    for ids in product(range(8), repeat=3):
        s = tuple(sum(points[b][j] for b in ids) for j in range(n))
        triples[ids] = (s, sum(V[b] for b in ids) % 4)
    cos = {i: wave(i, 6)[0] for i in range(-6, 7)}
    all_a = list(subsets(8))
    rect = terms = 0
    for B in subsets(8):
        data = []
        for a in range(8):
            vx = vy = 0
            for b in B:
                theta = sum(s*x*y for s, x, y in zip(signs, points[a], points[b]))
                r, t = mul(unit(U[a]+V[b]), wave(theta, n))
                vx += r
                vy += t
            data.append((vx, vy))
        full = sum(norm(v)**3 for v in data)
        hist = Counter(triples[t] for t in product(B, repeat=3))
        rhs_re = rhs_im = upper = 0
        for (s, i), p in hist.items():
            for (t, j), q in hist.items():
                val = p*q
                for r, x, y in zip(signs, s, t):
                    val *= cos[r*(x-y)]
                a0, b0 = unit(i-j)
                rhs_re += a0*val
                rhs_im += b0*val
                upper += abs(val)
        terms += len(B)**6
        assert rhs_im == 0
        assert full == (1 << n)*rhs_re <= (1 << n)*upper
        for A in all_a:
            rect += 1
            z = tuple(sum(data[a][i] for a in A) for i in (0, 1))
            partial = sum(norm(data[a])**3 for a in A)
            assert norm(z)**3 <= len(A)**5*partial <= len(A)**5*full
    print("Sixth moment: rectangles, expanded B-tuples", rect, terms)


def mixed():
    count = 0
    for a, b, c, d in product(range(4), repeat=4):
        for sign in (-1, 1):
            ph = {(i, j): mul(unit((a, b)[i] + (c, d)[j]),
                              wave(sign if i == j else -sign, 1))
                  for i, j in product(range(2), repeat=2)}
            diag = mul(ph[0, 0], ph[1, 1])
            cross = mul(ph[0, 1], ph[1, 0])
            assert mul(diag, (cross[0], -cross[1])) == wave(4*sign, 4)
            count += 1
    print("Mixed phase ratios", count)


def markers():
    cases = 0
    for w in (90, 91, 92, 311, 997):
        step = w//3
        for tail in range(step):
            end = 20*step + tail
            for slot in range(9*step, 10*step):
                seq = [j for j in range(0, end+1, step)
                       if 10*abs(j-slot) >= w]
                assert seq[0] <= w and end-seq[-1] <= w
                assert all(w <= 20*(b-a) and b-a <= 2*w
                           for a, b in zip(seq, seq[1:]))
                assert min(abs(j-slot)*20 for j in seq) >= w
                cases += 1
    print("Marker meshes", cases)


def certification():
    # Five active quartets and singleton cells with overlapping conditional
    # neighborhoods. The exact minimum radius is computed by full enumeration.
    slots = (0, 1, 2, 4, 6)
    size = 8
    words = list(product(range(4), repeat=len(slots)))
    def mask(i, s):
        return tuple(j for j, pos in enumerate(slots)
                     if min((pos-i) % size, (i-pos) % size) <= s)
    def label(i, v):
        if i in slots:
            return v[slots.index(i)]
        a, b, c, d, e = v
        if i == 3:
            return c if c % 2 else ((a+d) % 4 if d else e)
        if i == 5:
            return (d+e) % 4 if d else a ^ c
        return (a ^ e) if e else d
    def read(v, ids):
        return tuple(v[j] for j in ids)
    table = {}
    for i in range(size):
        for s in range(1+size//2):
            options = defaultdict(set)
            for v in words:
                options[read(v, mask(i,s))].add(label(i, v))
            table[i, s] = options
    classes = 0
    nontrivial = 0
    for correction in ((), (0,), (2, 3), (0, 2, 4)):
        groups = defaultdict(list)
        for v in words:
            h = tuple(next(s for s in range(1+size//2)
                           if len(table[i,s][read(v,mask(i,s))]) == 1)
                      for i in range(size))
            used = set(correction)
            for i, s in enumerate(h):
                if s:
                    used.update(mask(i, s))
            ids = tuple(sorted(used))
            groups[h, ids, read(v,ids)].append(v)
        for (h, ids, revealed), cell in groups.items():
            assert len(cell) == 4**(len(slots)-len(ids))
            for i in range(size):
                if h[i] > 0:
                    assert len({label(i, v) for v in cell}) == 1
            classes += 1
            nontrivial += len(cell) > 1
    assert nontrivial > 0
    print("Certified classes, nontrivial free products", classes, nontrivial)


if __name__ == "__main__":
    hellinger()
    columns()
    moments()
    mixed()
    markers()
    certification()
