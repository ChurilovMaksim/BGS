#!/usr/bin/env python3
"""Exact finite-field controls for bounded-degree independence packing.

The script tests distinct weighted degrees, not the analytic extrapolation
or transcendence of individual Floquet samples.
"""
from itertools import combinations_with_replacement
from math import comb
import json


def require(q, msg):
    if not q:
        raise ArithmeticError(msg)


def binary_field(k):
    """Build a field by exhibiting x as a full cycle of all nonzero residues."""
    end = 1 << k
    for modulus in range(end + 1, 2 * end, 2):
        powers = []
        a = 1
        for _ in range(end - 1):
            powers.append(a)
            a <<= 1
            if a >= end:
                a ^= modulus
        if a == 1 and len(set(powers)) == end - 1 and 0 not in powers:
            return modulus, powers
    raise ArithmeticError("no primitive polynomial within stated degree")


def check(k, degree):
    q = 1 << k
    polynomial, powers = binary_field(k * degree)
    order = len(powers)
    # The unique order-(q−1) multiplicative subgroup plus zero is F_q.
    subfield = [0] + powers[::order // (q - 1)]
    require(len(subfield) == q and len(set(subfield)) == q and 2 not in subfield,
            "wrong subfield or generator has degree too small")
    lookup = {y: j for j, y in enumerate(powers)}
    shifts = [1 + lookup[2 ^ v] for v in subfield]
    require(len(set(shifts)) == q, "coincident shifts")
    n = degree * (order + 1) + 1
    while n % 2 == 0 or n % 7 == 0:
        n += 1
    times = [n + s for s in shifts]
    require(all(n < t < 2 * n for t in times), "strict Heisenberg band missed")
    weighted_degrees = set()
    for d in range(degree + 1):
        modular_sums = set()
        for pack in combinations_with_replacement(range(q), d):
            residue = sum(shifts[i] - 1 for i in pack) % order
            weighted = sum(times[i] for i in pack)
            require(residue not in modular_sums, "Bose–Chowla control collision")
            require(weighted not in weighted_degrees, "Heisenberg weighted degree collision")
            modular_sums.add(residue)
            weighted_degrees.add(weighted)
        require(len(modular_sums) == comb(q + d - 1, d), "wrong multiset coverage")
    return {"q": q, "D": degree, "modulus": polynomial, "N": n,
            "samples": len(times), "weighted_degrees": len(weighted_degrees)}


if __name__ == "__main__":
    cases = [(k, d) for k in range(1, 5) for d in range(2, 6) if k * d <= 12]
    rows = [check(k, d) for k, d in cases]
    print(json.dumps({"rows": rows, "distinct_weighted_degrees": sum(r["weighted_degrees"] for r in rows)}, sort_keys=True))
