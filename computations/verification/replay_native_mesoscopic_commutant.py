#!/usr/bin/env python3
"""Exact finite bare cat support-orbit checks for the subspace Bessel mechanism.

The bare Weyl transport permutes finite labels. This arithmetic replay does
not verify nonlinear Egorov, mixing, or the physical asymptotic estimates.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from fractions import Fraction


def step(r, modulus):
    q, p = r
    return ((3 * q + 2 * p) % modulus, (4 * q + 3 * p) % modulus)


def run():
    tested_cases = 0
    inspected_orbits = 0
    accumulated = 0
    for N in (5, 7, 9, 15, 17, 19, 25, 29, 31, 47, 59, 71, 97, 101, 239, 431, 1009):
        for R in range(1, min(4, N // 2) + 1):
            low = {
                (q % N, p % N)
                for q in range(-R, R + 1)
                for p in range(-R, R + 1)
                if 0 < q * q + p * p <= R * R
            }
            visited = set()
            cycles = []
            for start in sorted(low):
                if start in visited:
                    continue
                points = []
                z = start
                while not points or z != start:
                    points.append(z)
                    assert z not in visited
                    visited.add(z)
                    z = step(z, N)
                cycles.append((len(points), len(set(points) & low)))
            exact_ratio = max(Fraction(hits, period) for period, hits in cycles)
            inspected_orbits += len(cycles)
            assert 0 < exact_ratio <= 1
            if (0, 0) in low:
                raise AssertionError("constant must be excluded")
            for gap in (1, 2, 3, 5, 8, 13):
                for q in (2, 3, 5, 8):
                    counts = Counter(low)
                    moved = low
                    for _ in range(1, q):
                        for _ in range(gap):
                            moved = {step(z, N) for z in moved}
                        counts.update(moved)
                    assert len(moved) == len(low)
                    assert sum(counts.values()) == q * len(low)
                    assert q * exact_ratio <= max(counts.values())
                    accumulated += sum(counts.values())
                    tested_cases += 1
    print("Exact subspace block-Gram tests:", tested_cases)
    print("Nonconstant bare cycles and support visits:", inspected_orbits, accumulated)


if __name__ == "__main__":
    run()
