#!/usr/bin/env python3
"""Exact finite checks for the sharp trace simplex and three-anchor geometry."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import comb


def choose(n, k):
    return comb(n, k) if n >= k >= 0 else 0


def subset_moment(n, clocks):
    terms = [(0, 1)]
    for h in clocks:
        terms += [(total + h, -sign) for total, sign in terms]
    return sum(sign * max(n - total, 0) for total, sign in terms)


def compositions(total, size):
    if size == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - size + 2):
        for rest in compositions(total - first, size - 1):
            yield (first, *rest)


def closed_cumulative(n, t, d):
    return sum(
        (-1) ** (d - 2 - i) * choose(d - 2, i)
        * choose(n + i, d - 1) * choose(t - n + d - 1 - i, d)
        for i in range(d - 1)
    )


def vandermonde_moment(n, clocks):
    # Fix the first Vandermonde permutation by symmetry in the eigenangles.
    # Its n! equivalent copies cancel the density normalization n!.
    result = 0
    for labels in product(range(n), repeat=len(clocks) + 1):
        exponents = list(range(n))
        for index, h in zip(labels, (*clocks, -sum(clocks))):
            exponents[index] += h
        if sorted(exponents) == list(range(n)):
            inversions = sum(
                exponents[i] > exponents[j]
                for i in range(n) for j in range(i + 1, n)
            )
            result += (-1) ** inversions
    return result


ROOTS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def conj(a):
    return a[0], -a[1]


def norm2(a):
    return a[0] ** 2 + a[1] ** 2


def gsum(terms):
    out = (0, 0)
    for term in terms:
        out = add(out, term)
    return out


def check_variance(counts, t):
    n = sum(counts)
    traces = [
        tuple(sum(counts[j] * ROOTS[d * j % 4][k] for j in range(4)) for k in range(2))
        for d in range(t + 1)
    ]
    s = sum(norm2(x) for x in traces[1:])
    c = gsum(
        mul(conj(mul(traces[h], traces[l])), traces[h + l])
        for h in range(1, t + 1) for l in range(1, t - h + 1)
    )
    field = [
        gsum(mul(conj(traces[d]), ROOTS[d * j % 4]) for d in range(1, t + 1))
        for j in range(4)
    ]
    assert gsum((counts[j] * f[0], counts[j] * f[1])
                for j, f in enumerate(field)) == (s, 0)
    assert sum(counts[j] * norm2(f) for j, f in enumerate(field)) == n * s + 2 * c[0]
    v = sum(counts[j] * norm2((n * f[0] - s, n * f[1]))
            for j, f in enumerate(field))
    assert 2 * c[0] * n**2 == n * s**2 - n**3 * s + v
    assert 8 * c[0] >= -n**3


def check_anchor_grids():
    pure = slivers = 0
    for m in range(10, 23):
        for a, b, c in product(range(2, 8), repeat=3):
            lengths = (a, b, c)
            t = m - sum(lengths)
            if t < 1:
                continue
            masks = [[sum(1 << ((i + j) % m) for j in range(length))
                      for i in range(m)] for length in lengths]
            disjoint = [0, 0]
            common = 0
            for j, k in product(range(m), repeat=2):
                starts = (0, j, k)
                union = masks[0][0] | masks[1][j] | masks[2][k]
                r = sum(lengths) - union.bit_count()
                if not r:
                    disjoint[j > k] += 1
                    common += (j, k) == (a, a + b)
                    pure += 1
                elif 2 * r < min(lengths):
                    order = (0, 1, 2) if j < k else (0, 2, 1)
                    assert len(set(starts)) == 3
                    gaps = [
                        (starts[order[(ell + 1) % 3]] - starts[i]) % m - lengths[i]
                        for ell, i in enumerate(order)
                    ]
                    assert sum(gaps) == t
                    assert sum(max(-g, 0) for g in gaps) == r
                    assert 1 <= sum(g < 0 for g in gaps) <= 2
                    slivers += 1
            assert disjoint == [choose(t + 2, 2)] * 2
            assert common == 1
    return pure, slivers


def main():
    direct = cumulative = variance = 0
    for n in range(1, 5):
        for d in range(2, 5):
            for clocks in product(range(1, 4), repeat=d):
                assert subset_moment(n, clocks) == vandermonde_moment(n, clocks)
                direct += 1
    for n in range(1, 14):
        for d in range(2, 8):
            running = 0
            for t in range(15):
                running += sum(subset_moment(n, h) for h in compositions(t, d))
                assert running == closed_cumulative(n, t, d)
                if t <= n:
                    assert running == 0
                if t == n + 1:
                    assert running == (-1) ** (d - 2) * choose(n, d - 1)
                if d == 2:
                    assert running == choose(max(t - n, 0) + 1, 2) * n
                cumulative += 1
    for n in range(1, 9):
        for a, b, c in product(range(n + 1), repeat=3):
            if a + b + c <= n:
                for t in range(1, 10):
                    check_variance((a, b, c, n - a - b - c), t)
                    variance += 1
    pure, slivers = check_anchor_grids()
    print(
        f"PASS: {direct} CUE Vandermonde moments, {cumulative} finite cumulative identities, "
        f"{variance} Gaussian-integer empirical variances, {pure} disjoint anchor placements "
        f"and {slivers} short-overlap placements."
    )


if __name__ == "__main__":
    main()
