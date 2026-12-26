"""Exact small prime Fourier nonbacktracking replay (not a proof of the limiting theorem).

For D prime, direct cycle phase counts reduce mod Phi_D=1+x+...+x^(D-1).
Checks all cyclic adjacent inequalities on both sides; no globally disjoint-label
restriction. The comparator polynomial is the exact flat Bass formula.
Executed locally: 15/15 exact rational comparisons passed for D=2,3,5; l=1..5.
"""
from fractions import Fraction as Q
from itertools import product


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def flat_bass(D, l):
    """Z_l = -l[t^l] log P_D(t), closed coefficient recurrence."""
    check(D >= 2 and l >= 1, (D, l))
    a = 1 - Q(2, D)
    b = (1 - Q(1, D)) ** 2
    v1 = -a
    if l == 1:
        v = v1
    else:
        v0, v1 = v1, a * a - 2 * b
        for _ in range(3, l + 1):
            v0, v1 = v1, -a * v1 - b * v0
        v = v1
    return Q(D * D - 2 * D, D ** l) + D * v


def direct_prime(D, l):
    """Exact direct Fourier cycle with phase exp(2pi i sum_i (a_{i+1}-a_i)b_i/D)."""
    words = [t for t in product(range(D), repeat=l)
             if all(t[i] != t[(i + 1) % l] for i in range(l))]
    counts = [0] * D
    for a in words:
        diffs = [a[(i + 1) % l] - a[i] for i in range(l)]
        for b in words:
            counts[sum(x * y for x, y in zip(diffs, b)) % D] += 1
    # In the tested prime cases the nonzero phase counts coincide, proving
    # directly that sum_j counts[j]*zeta_D^j = counts[0]-counts[1].
    check(len(set(counts[1:])) == 1, (D, l, counts))
    return Q(counts[0] - counts[1], D ** l)


if __name__ == "__main__":
    records = []
    for D in (2, 3, 5):
        for l in range(1, 6):
            expected, direct = flat_bass(D, l), direct_prime(D, l)
            check(expected == direct, (D, l, expected, direct))
            records.append((D, l, direct))
    for record in records:
        print(*record)
    print("exact rational agreement: 15/15")
