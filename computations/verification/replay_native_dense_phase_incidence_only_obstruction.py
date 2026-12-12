#!/usr/bin/env python3
"""Exact finite checks for the incidence-only obstruction (O1)-(O6).

Python 3.9+, standard library only. Integer arithmetic; no randomness, files
or network. Enumerate at most 10395 fixed-point-free involutions per size.
All connected examples at even s=2,4,6 use deliberately chosen integral
impulses on 20-date arcs, m=40s, N=m-1, H=2 and delta=1/(100 sqrt(N)).
For the **bare** linear map the image of a chord is a chord, so the exact
phase difference consists of the signed triangles alone. Check this with
rational lifts and both branches of the comb winding. These small fixtures
test signs, order, padded threshold bits and dimensions, not a physical
nonlinear asymptotic or the probability/exclusion estimates. The separate
minimal-array experiment below tests reconstruction only on its finite
synthetic masks, not on all supersets of required bits.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations
from math import comb, factorial


def pairings(items):
    if not items:
        yield {}
        return
    a = items[0]
    for j in range(1, len(items)):
        b = items[j]
        for other in pairings(items[1:j] + items[j+1:]):
            yield {a: b, b: a, **other}


def connected(s):
    out = []
    n = 2 * s
    for pi in pairings(tuple(range(n))):
        assert all(pi[i] != i and pi[pi[i]] == i for i in range(n))
        order = [0]
        while True:
            k = pi[(order[-1] + 1) % n]
            if k == 0:
                break
            order.append(k)
        if len(order) == n:
            out.append((pi, order))
    expected = 0 if s % 2 else factorial(n) // (2**s * factorial(s + 1))
    assert len(out) == expected
    return out


def starts(cuts, m, order, first):
    n = len(cuts)
    lengths = [(cuts[(i + 1) % n] - cuts[i]) % m for i in range(n)]
    assert sum(lengths) == m and min(lengths) > 0
    target = [None] * n
    t = first
    for i in order:
        target[i] = t
        t = (t + lengths[i]) % m
    assert t == first
    return lengths, target


def minimal_masks(cases):
    # For exact minimal records, an interior sample of each grid cell
    # sees one target date. Equal signatures imply equal permutations.
    m, step, pad = 47, 5, 1
    grid = list(range(0, (m // step) * step, step))
    seen = set()
    for s in (2, 4):
        for cuts in combinations(grid, 2 * s):
            for _, order in cases[s]:
                for t in range(m):
                    lengths, target = starts(cuts, m, order, t)
                    bits = [set() for _ in range(m)]
                    for a, b, size in zip(cuts, target, lengths):
                        for j in range(-pad, size + pad + 1):
                            bits[(a + j) % m].add((b + j) % m)
                    samples = [(i + 2) % m for i in grid]
                    assert all(len(bits[i]) == 1 for i in samples)
                    sig = tuple((next(iter(bits[i])) - i) % m for i in samples)
                    assert tuple(grid[k] for k in range(len(grid))
                                 if sig[k] != sig[k-1]) == cuts
                    assert sig not in seen
                    seen.add(sig)
    assert len(seen) == m * sum(comb(len(grid), 2*s) * len(cases[s]) for s in (2, 4))
    return len(seen)


def linear(q, p):
    return 3 * q - 4 * p, 3 * p - 2 * q


def orbit(impulses):
    # Solve z_{j+1}=L z_j-v_j with z_m=z_0 in R^2. The denominator
    # is D=|det(L^m-I)|. Use the displayed integer lifts throughout.
    a, b, r, t = 1, 0, 0, 0
    for v, w in impulses:
        a, b = linear(a, b)
        r, t = linear(r, t)
        r += v
        t += w
    a -= 1
    den = 2 * a
    assert a*a - 2*b*b == -den
    q, p = -a*r + 2*b*t, b*r - a*t
    points = []
    action = 0  # denominator 2D
    for v, w in impulses:
        points.append((q, p))
        q, p = linear(q, p)
        q -= den * v
        p -= den * w
        action += -q*w + p*v + den*v*w
    assert (q, p) == points[0]
    residues = {(x % den, y % den) for x, y in points}
    assert len(residues) == len(points)  # primitive
    return den, points, residues, action


def exact_relinks(s, cases):
    n = 2 * s
    m, pad = 20 * n, 2
    dimension = m - 1
    cuts = list(range(0, m, 20))
    arcs = []
    for i in range(n):
        arc = [(0, 0)] * 20
        arc[9] = (i % 5 - 2, i // 5 + 1)
        arcs.append(arc)
    # Since L == I mod 2 the winding parity is the sum of the impulse
    # parities and is unchanged by reordering. Both odd-K signs occur.
    impulses = sum(arcs, [])
    odd_sign = (sum(u for u, _ in impulses) * sum(v for _, v in impulses)) % 2
    assert odd_sign == int(s in (4, 6))
    den, x, xset, ax = orbit(impulses)
    positive = negative = zero = nbits = 0
    for pi, order in cases:
        dy, y, yset, ay = orbit([v for i in order for v in arcs[i]])
        assert den == dy and xset.isdisjoint(yset)
        sizes, target = starts(cuts, m, order, 0)
        for a, b, size in zip(cuts, target, sizes):
            for j in range(-pad, size + pad + 1):
                u, v = x[(a+j) % m]
                r, t = y[(b+j) % m]
                # Standard sup dominates the stipulated eigenbasis sup.
                # This checks the selected bits without rounding the radius.
                h = max(abs(u-r), abs(v-t))
                assert 10000 * dimension * h*h <= den**2
                nbits += 1
        triangles = 0
        for j in range(n):
            # Jump x_j -> x_{pi(j)} goes through the common y endpoint.
            # p dq on this triangle is minus its oriented q,p area.
            q, p = x[cuts[j]]
            u, v = x[cuts[pi[j]]]
            r, t = y[target[pi[j]]]
            triangles -= (r-q)*(v-p) - (t-p)*(u-q)
        # Compare folded comb action and signed triangles modulo one,
        # clearing the denominator 2 D^2. The last inequality gives
        # an absolute scaled angle < pi/4, using only integer arithmetic.
        assert (den*(ay-ax) - triangles) % (2 * den**2) == 0
        assert 8 * dimension * abs(triangles) < 2 * den**2
        positive += triangles > 0
        negative += triangles < 0
        zero += triangles == 0
    return positive, negative, zero, nbits


def main():
    cases = {s: connected(s) for s in range(1, 7)}
    print("Connected matching counts:", [len(cases[s]) for s in cases])
    print("Distinct minimal-mask signatures:", minimal_masks(cases))
    rows = [exact_relinks(s, cases[s]) for s in (2, 4, 6)]
    pos, neg, zero, nbits = (sum(col) for col in zip(*rows))
    assert (pos, neg, zero, nbits) == (187, 1319, 1, 449800)
    print(f"PASS exact bare relinks: {pos} positive, {neg} negative, {zero} zero "
          f"signed triangle areas; {nbits} padded bit tests with multiplicity.")


if __name__ == "__main__":
    main()
