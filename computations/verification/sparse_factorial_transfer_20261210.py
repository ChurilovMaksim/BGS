#!/usr/bin/env python3
"""Exact finite checks for sparse-label factorial transfer; stdlib, no RNG.

Run: python3 computations/verification/sparse_factorial_transfer_20261210.py
No eigenspectra are computed.  A finite replay is not a limiting proof.
"""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, perm
import json


def must(ok, context):
    if not ok:
        raise ArithmeticError(str(context))


def falling(n, k):
    return perm(n, k) if n >= k else 0


def block_checks():
    tests = high = 0
    for q in range(1, 6):
        for cells in product((0, 1, 2, 3, 4, 8, 12), repeat=q):
            n = sum(cells)
            for k in range(2, 7):
                p = sum(falling(x, k) for x in cells)
                rhs = q ** (k - 1) * p
                must(max(0, n - q * (k - 1)) ** k <= rhs, (q, cells, k, p))
                if n >= 2 * q * (k - 1):
                    must(n**k <= 2**k * rhs, ("high", q, cells, k))
                    high += 1
                tests += 1
    return {"high_cell_cases": high, "cropped_power_cases": tests}


def dist(x, y, period):
    return min((x - y) % period, (y - x) % period)


def local_counts(positions, period, radius, k, bad):
    """Count ordered distinct k-tuples by sets, testing every possible anchor."""
    total = incident = 0
    for labels in combinations(range(len(positions)), k):
        anchors = sum(all(dist(positions[a], positions[b], period) <= radius
                          for b in labels) for a in labels)
        weight = anchors * factorial(k - 1)
        total += weight
        if any(a in bad for a in labels):
            incident += weight
    return total, incident


def circle_checks():
    # Coordinates are fine-cell centres on the integer circle; include a seam
    # crossing, antipodes, repeated positions, sparse marks and tied occupancies.
    configurations = (
        (2, 6, [0, 1, 2, 3, 4, 5, 6, 8, 11]),
        (2, 6, [0, 0, 0, 0, 1, 2, 5, 6, 10, 11, 11]),
        (3, 5, [0, 0, 0, 1, 2, 4, 4, 7, 12, 14, 14]),
        (3, 5, [0, 3, 6, 9, 12]),
        (1, 6, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
        (2, 4, [0, 0, 0, 1, 2, 7, 7]),
    )
    tests = positives = tighter_pair = 0
    for q, coarse, positions in configurations:
        period = q * coarse
        n = len(positions)
        fine = [positions.count(i) for i in range(period)]
        for k, radius in product(range(2, 6), (0, 1, q)):
            # An arbitrary bad label in a contributing anchored tuple is at
            # distance <= 2*radius from every other label.
            degree = min(coarse, 1 + 2 * ((2 * radius + q - 1) // q))
            q_neigh = degree * q
            P = sum(falling(i, k) for i in fine)
            full_small_ball, _ = local_counts(positions, period, 1, k, ())
            must(P <= full_small_ball, (positions, k, P, full_small_ball))
            for bad in (set(), {0}, {n-1}, set(range(0, n, 3)), set(range(n))):
                total, bad_count = local_counts(positions, period, radius, k, bad)
                bound = k * ((2*q_neigh*(k-1))**(k-1) * len(bad) +
                             2**k * q_neigh**(k-1) * degree * P)
                must(0 <= bad_count <= total and bad_count <= bound,
                     (q, coarse, positions, k, radius, bad, bad_count, bound))
                if k == 2:
                    # For pairs both endpoints are within radius, not 2*radius.
                    D = min(coarse, 1 + 2 * ((radius + q - 1) // q))
                    sharper = 4*q*D*(len(bad) + 2*P)
                    must(bad_count <= sharper, ("pair", bad_count, sharper))
                    tighter_pair += 1
                diameter_bad = factorial(k) * sum(
                    any(a in bad for a in labels)
                    and all(dist(positions[a], positions[b], period) <= radius
                            for a, b in combinations(labels, 2))
                    for labels in combinations(range(n), k)
                )
                d_R = 2 * ((radius + q - 1) // q) + 3
                deletion_bound = (
                    k * (d_R * q) ** (k - 1)
                    * ((2 * (k - 1)) ** (k - 1) * len(bad) + 2**k * P)
                )
                must(diameter_bad <= deletion_bound,
                     ("diameter", diameter_bad, deletion_bound, k, radius))
                if k == 2:
                    must(diameter_bad <= 4 * d_R * q * (len(bad) + P),
                         ("pair diameter", diameter_bad, k, radius))
                positives += int(bad_count > 0)
                tests += 1
    return {"circle_cases": tests, "circle_cases_with_bad_tuple": positives,
            "sharper_pair_cases": tighter_pair}


def packet_checks():
    # N=n^k. Put n exceptional equally spaced points in a gap of length n
    # in the clock background. At radius <1 there are no other ordered
    # factorial tuples for large n. No enumeration of n^k background is needed.
    tests = 0
    for k in range(2, 7):
        p = k - 1
        for n in (16, 32, 64, 128, 256):
            for d in (Fraction(1, 16), Fraction(1, 8), Fraction(1, 4)):
                h = int(n*d)
                neighbours = [min(n-1, i+h) - max(0, i-h) for i in range(n)]
                count = sum(falling(m, p) for m in neighbours)
                # Independent enumeration of distinct ordered labels at n=16;
                # a linear metric is implemented as a sufficiently large circle.
                if n == 16:
                    direct, _ = local_counts(list(range(n)), 4*n, h, k, ())
                    must(direct == count, ("ordered count", k, n, d))
                limit = (1-2*d)*(2*d)**p + Fraction(2, k)*((2*d)**k - d**k)
                observed = Fraction(count, n**k)
                # Endpoint rounding, sampling without replacement and a
                # Lipschitz Riemann sum each cost O_k(1/n).
                err = Fraction(3*p + p*(p-1)//2, n)
                must(abs(observed-limit) <= err, ("limit check", k, n, d))
                must((1-2*d)*(2*d)**p <= limit <= (2*d)**p, ("order", k, d))
                tests += 1
    return {"boundary_packet_cases": tests,
            "packet_density": "n/N=n^(1-k)",
            "packet_k_tuple_mass_at_radius_one": "(n)_k/n^k -> 1"}


if __name__ == "__main__":
    print(json.dumps({**block_checks(), **circle_checks(), **packet_checks(),
                      "arithmetic": "integers and rational numbers",
                      "scope": "finite synthetic examples, no kicked-map traces"},
                     sort_keys=True, indent=2))
