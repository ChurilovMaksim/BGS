#!/usr/bin/env python3
"""Exact finite maximal-run fixtures for X1-X10 (the linear cat only).

Standard-library Python 3.9+, no randomness or files, integer arithmetic.
For s=2,4,6 take every matching giving one target cycle. Use a constructed
periodic source with 2s unequal arc lengths 24,...,23+2s, one impulse on
each side of every cut, N=m-1 odd, H=2, delta=1/(50000 sqrt(N)).
There are at most 10395 candidate involutions at one size. Verify every
required one and zero against the exact eigenbasis quotient sup norm,
and compare the folded comb action difference with the oriented sum of
join triangles modulo one. On the linear map all image ribbons vanish.

These controlled fixtures have much shorter gaps than those in the
asymptotic proof. They do not check the nonlinear kick, the uniform
transfer estimates, the lower bound on weighted mass, or any spectral law.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import factorial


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


def accepted(x, y, den, n):
    """Check d_*(x,y) <= delta on a small lift by exact integer squaring."""
    q, p = (abs(u - v) for u, v in zip(x, y))
    # d_* = (|q|/sqrt(2) + |p|)/(2 D); each nonzero integer lattice
    # vector has norm >= 1/(2 sqrt(2)), so the lift below is shortest.
    assert 100 * max(q, p) < den
    c = 50000**2 * n
    res = 8 * den**2 - c * (q*q + 2*p*p)
    return res >= 0 and res*res >= 8 * c*c * p*p * q*q


def fixtures(s):
    k = 2*s
    pad, delay = 2, 9
    lengths = list(range(24, 24 + k))
    cuts = [sum(lengths[:i]) for i in range(k)]
    m = sum(lengths)
    n = m - 1
    assert n % 2 == 1
    npos = nneg = nzero = ones = zeros = 0
    for pi, order in connected(s):
        sig = [1 if i < pi[i] else -1 for i in range(k)]
        arcs = []
        for i in range(k):
            arc = [(0, 0)] * lengths[i]
            arc[delay] = (sig[i], 0)
            j = (i + 1) % k
            arc[-delay-2] = (sig[j] * (-1)**min(j, pi[j]), 0)
            arcs.append(arc)
        den, x, xset, ax = orbit(sum(arcs, []))
        dy, y, yset, ay = orbit([v for i in order for v in arcs[i]])
        assert den == dy and xset.isdisjoint(yset)
        sizes, target = starts(cuts, m, order, 0)
        assert sizes == lengths
        # Re-read with the roots transposed. The new source is the
        # sorted list of target starts; its successor in old labels is
        # pi*c, and pi*(pi*c)=c. Thus every inverse comparison,
        # including its maximal-run terminal zero, is the swapped bit.
        assert [target[j] for j in order] == sorted(target)
        inverse_order = [order.index(j) for j in range(k)]
        inverse_pi = [order.index(pi[j]) for j in order]
        for j in range(k):
            assert inverse_pi[(inverse_order[j]+1) % k] == inverse_order[(j+1) % k]
        inverse_sizes, inverse_starts = starts(sorted(target), m, inverse_order, 0)
        assert inverse_sizes == [sizes[i] for i in order]
        assert inverse_starts == [cuts[i] for i in order]
        for a, b, size in zip(cuts, target, sizes):
            for j in range(-pad, size + pad + 1):
                assert accepted(x[(a+j) % m], y[(b+j) % m], den, n)
                ones += 1
            j = size + pad + 1
            assert not accepted(x[(a+j) % m], y[(b+j) % m], den, n)
            zeros += 1
        triangles = 0
        for j in range(k):
            q, p = x[cuts[j]]
            u, v = x[cuts[pi[j]]]
            r, t = y[target[pi[j]]]
            triangles -= (r-q)*(v-p) - (t-p)*(u-q)
        # Compare folded comb action and signed triangles modulo one.
        # Both integers below represent numerators at denominator 2 D^2.
        assert (den*(ay-ax) - triangles) % (2 * den**2) == 0
        npos += triangles > 0
        nneg += triangles < 0
        nzero += triangles == 0
    return npos, nneg, nzero, ones, zeros


def main():
    rows = [fixtures(s) for s in (2, 4, 6)]
    pos, neg, zero, ones, zeros = (sum(col) for col in zip(*rows))
    assert (pos, neg, zero, ones, zeros) == (928, 578, 1, 620372, 17992)
    print(f"PASS bare maximal padded runs: {ones} required matches and {zeros} "
          f"terminal mismatches (including multiplicities); exact signed triangle "
          f"sums: {pos} positive, {neg} negative, {zero} zero.")


if __name__ == "__main__":
    main()
